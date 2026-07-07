#!/usr/bin/env python3
"""Fine-tune a causal language model for Kevin-style article rewriting with LoRA/QLoRA."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-model", required=True, help="Hugging Face causal/instruct base model id or local path.")
    parser.add_argument("--train-file", default="data/rewriter_sft/train.jsonl")
    parser.add_argument("--validation-file", default="data/rewriter_sft/validation.jsonl")
    parser.add_argument("--output-dir", default="models/kevin_rewriter_adapter")
    parser.add_argument("--max-length", type=int, default=4096)
    parser.add_argument("--epochs", type=float, default=3)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--gradient-accumulation-steps", type=int, default=8)
    parser.add_argument("--lora-r", type=int, default=16)
    parser.add_argument("--lora-alpha", type=int, default=32)
    parser.add_argument("--lora-dropout", type=float, default=0.05)
    parser.add_argument(
        "--target-modules",
        default="q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj",
        help="Comma-separated LoRA target module names.",
    )
    parser.add_argument("--no-4bit", action="store_true", help="Disable 4-bit QLoRA loading.")
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def _require_finetune_dependencies():
    try:
        import torch
        from datasets import load_dataset
        from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
        from transformers import (
            AutoModelForCausalLM,
            AutoTokenizer,
            BitsAndBytesConfig,
            DataCollatorForLanguageModeling,
            Trainer,
            TrainingArguments,
        )
    except ImportError as exc:
        raise SystemExit(
            "Fine-tuning dependencies are missing. Install them with:\n"
            "  python -m pip install -r requirements-finetune.txt"
        ) from exc

    return {
        "torch": torch,
        "load_dataset": load_dataset,
        "LoraConfig": LoraConfig,
        "get_peft_model": get_peft_model,
        "prepare_model_for_kbit_training": prepare_model_for_kbit_training,
        "AutoModelForCausalLM": AutoModelForCausalLM,
        "AutoTokenizer": AutoTokenizer,
        "BitsAndBytesConfig": BitsAndBytesConfig,
        "DataCollatorForLanguageModeling": DataCollatorForLanguageModeling,
        "Trainer": Trainer,
        "TrainingArguments": TrainingArguments,
    }


def main() -> None:
    args = parse_args()
    deps = _require_finetune_dependencies()
    torch = deps["torch"]

    if not torch.cuda.is_available():
        print(
            "Warning: CUDA is not available. Training may be extremely slow and 4-bit QLoRA "
            "will be disabled. Use a GPU runtime for practical fine-tuning."
        )

    if not Path(args.train_file).exists():
        raise SystemExit(f"Missing train file: {args.train_file}. Run prepare_rewriter_sft_data.py first.")

    tokenizer = deps["AutoTokenizer"].from_pretrained(args.base_model, use_fast=True, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    use_4bit = not args.no_4bit and torch.cuda.is_available()
    quantization_config = None
    if use_4bit:
        quantization_config = deps["BitsAndBytesConfig"](
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
            bnb_4bit_use_double_quant=True,
        )

    model = deps["AutoModelForCausalLM"].from_pretrained(
        args.base_model,
        device_map="auto" if torch.cuda.is_available() else None,
        quantization_config=quantization_config,
        torch_dtype=torch.bfloat16 if torch.cuda.is_available() and torch.cuda.is_bf16_supported() else None,
        trust_remote_code=True,
    )
    model.config.use_cache = False

    if use_4bit:
        model = deps["prepare_model_for_kbit_training"](model)

    lora_config = deps["LoraConfig"](
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        lora_dropout=args.lora_dropout,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=[item.strip() for item in args.target_modules.split(",") if item.strip()],
    )
    model = deps["get_peft_model"](model, lora_config)
    model.print_trainable_parameters()

    data_files = {"train": args.train_file}
    if Path(args.validation_file).exists():
        data_files["validation"] = args.validation_file
    dataset = deps["load_dataset"]("json", data_files=data_files)

    def format_messages(row):
        if getattr(tokenizer, "chat_template", None):
            return tokenizer.apply_chat_template(row["messages"], tokenize=False, add_generation_prompt=False)
        parts = []
        for message in row["messages"]:
            parts.append(f"{message['role'].upper()}:\n{message['content']}")
        return "\n\n".join(parts) + tokenizer.eos_token

    def tokenize(row):
        text = format_messages(row)
        return tokenizer(text, truncation=True, max_length=args.max_length)

    tokenized = dataset.map(tokenize, remove_columns=dataset["train"].column_names)
    collator = deps["DataCollatorForLanguageModeling"](tokenizer=tokenizer, mlm=False)

    training_args = deps["TrainingArguments"](
        output_dir=args.output_dir,
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=1,
        gradient_accumulation_steps=args.gradient_accumulation_steps,
        learning_rate=args.learning_rate,
        lr_scheduler_type="cosine",
        warmup_ratio=0.03,
        logging_steps=5,
        eval_strategy="steps" if "validation" in tokenized else "no",
        eval_steps=25,
        save_steps=25,
        save_total_limit=2,
        bf16=torch.cuda.is_available() and torch.cuda.is_bf16_supported(),
        fp16=torch.cuda.is_available() and not torch.cuda.is_bf16_supported(),
        report_to="none",
        seed=args.seed,
    )

    trainer = deps["Trainer"](
        model=model,
        args=training_args,
        train_dataset=tokenized["train"],
        eval_dataset=tokenized.get("validation"),
        data_collator=collator,
    )
    trainer.train()
    trainer.save_model(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)
    print(f"Saved Kevin rewriter adapter: {args.output_dir}")


if __name__ == "__main__":
    main()
