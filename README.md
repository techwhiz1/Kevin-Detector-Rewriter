# Kevin Authorship Detector and Rewriter

This project contains two separate components:

- a binary detector that scores whether an article matches Kevin's writing style
- a Kevin-style rewrite assistant that builds a trained style profile, retrieves similar Kevin examples, and creates a rewrite prompt or conservative local draft

The current dataset is expected to use this CSV shape:

```csv
article_id,text,label,author
1,"Full article text...",1,Kevin
2,"Full article text...",0,Other author
```

`label=1` means Kevin, and `label=0` means not Kevin.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Train

Train the detector:

```bash
python train_model.py --data data.csv
```

The training script:

- strips direct author-name leakage such as `By Kevin Vincent`
- trains a character n-gram and stylometric logistic-regression classifier
- evaluates on a stratified holdout split
- saves the final model to `models/kevin_detector.joblib`
- saves run metadata to `models/kevin_detector.metadata.json`

Train the rewriter style profile:

```bash
python train_rewriter.py --data data.csv
```

The rewriter training script:

- uses only `label=1` Kevin articles
- strips direct author-name leakage
- learns Kevin corpus style statistics
- builds a TF-IDF retrieval index over Kevin articles
- saves the profile to `models/kevin_rewriter_profile.joblib`
- saves a readable summary to `models/kevin_rewriter_profile.summary.json`

## Predict

Score raw text:

```bash
python predict.py --text "Paste article text here"
```

Score a text file:

```bash
python predict.py --file unknown_article.txt
```

Example output:

```json
{
  "kevin_score": 87.42,
  "predicted_label": "kevin",
  "threshold": 50
}
```

The score is a model probability scaled to `0-100`. Treat it as a ranking/confidence score, not proof of authorship.

## Rewrite

Create a rewrite prompt and a conservative local draft:

```bash
python rewrite_article.py --file unknown_article.txt --output rewritten.md
```

Prompt only:

```bash
python rewrite_article.py --file unknown_article.txt --mode prompt
```

Draft only:

```bash
python rewrite_article.py --file unknown_article.txt --mode draft
```

The prompt is intended for a generative LLM. The local draft is deliberately conservative: it restructures the input toward Kevin-like article cadence while preserving the original facts and wording. For production-quality rewriting, use the prompt with a capable generative model, then score the result with `predict.py`.

## Fine-Tune Rewriter

The prompt/profile rewriter is not a true generative model. To train a generative Kevin-style rewriter, first create supervised fine-tuning data from the Kevin articles:

```bash
python prepare_rewriter_sft_data.py --data data.csv
```

This writes:

- `data/rewriter_sft/train.jsonl`
- `data/rewriter_sft/validation.jsonl`
- `data/rewriter_sft/test.jsonl`

Install the heavier fine-tuning stack in a GPU environment. Do not install `torch` from this requirements file; Colab and Kaggle usually already include PyTorch, and installing it again can download several GB of NVIDIA wheels and fill the disk.

```bash
python -m pip install --no-cache-dir -r requirements-finetune.txt
```

Check PyTorch:

```bash
python - <<'PY'
import torch
print(torch.__version__)
print("cuda:", torch.cuda.is_available())
PY
```

Train a LoRA/QLoRA adapter:

```bash
python finetune_rewriter.py \
  --base-model YOUR_HF_CAUSAL_INSTRUCT_MODEL \
  --train-file data/rewriter_sft/train.jsonl \
  --validation-file data/rewriter_sft/validation.jsonl \
  --output-dir models/kevin_rewriter_adapter
```

Generate with the fine-tuned adapter:

```bash
python rewrite_article.py \
  --file unknown_article.txt \
  --mode finetuned \
  --base-model YOUR_HF_CAUSAL_INSTRUCT_MODEL \
  --adapter models/kevin_rewriter_adapter \
  --output rewritten.md
```

The fine-tuned adapter needs the same base model at generation time. The current local environment does not expose a CUDA GPU, so run the actual training on a GPU machine, Colab, Kaggle, or a cloud instance.

## Notes

For best results, keep the negative examples similar to Kevin's articles in topic, publication type, publication date, and article length. Otherwise, the model may learn topic or source differences instead of writing style.

Do not present generated rewrites as articles actually written by Kevin. Label them as AI-generated drafts using Kevin's editorial characteristics.
