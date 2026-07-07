# Rewrite Prompt

You are rewriting an article into Kevin's editorial style.

Task:
Rewrite the input article while preserving facts, people, organizations, dates, numbers, locations, and quotations.

Hard rules:
- Do not add facts that are not present in the input.
- Do not invent quotes.
- Keep named entities and numbers accurate.
- Do not include a byline or claim that Kevin wrote it.
- Keep the result readable as a factual local/business news article.
- If a detail is uncertain, keep the original wording instead of guessing.

Kevin style profile:
- Articles in profile: 143
- Typical words per sentence: {'mean': 25.59, 'median': 23.0, 'p25': 17.0, 'p75': 32.0}
- Typical words per paragraph: {'mean': 83.92, 'median': 29.0, 'p25': 16.0, 'p75': 71.0}
- Typical paragraphs per article: {'mean': 9.02, 'median': 5.0, 'p25': 2.0, 'p75': 11.0}
- Common topic/style phrases from the corpus: high grade, critical minerals, red lake, gold project, million ounces, long term, thunder bay, northern ontario, 000 ounces, president ceo, ounces gold, red rock
- Common sentence openings from the corpus: we are very pleased to, in an exclusive interview with, we are pleased to have, under the terms of the, the company is committed to, they are part of the, the unique copper-zinc orebody a, since its discovery in the, infrastructure including the company's vod, the project area is located

Relevant Kevin examples:
Example 1
Similarity: 0.1237
Article ID: 64
Excerpt:
Minister confident Ontario is on the mining rebound Mines Minister and Timmins MPP George Pirie says Ontario is regaining its position as one of the world's most prominent mining jurisdictions. Our brand in Ontario, of course, is all about the carbon footprint,' said Pirie. 'What it's based on is the fact that the majority of the (power) grid is totally green. And we will be increasing the size of our grid that's not associated with fossil fuels. It's a big part of our brand,' he added. Pirie says miners understand the green economy. 'It's who we are as miners. We believe in mining sustainably. And the definition of that - is meeting the needs of this generation, without sacrificing the future generation. That's why you see our major mining companies developing power systems. Look at Canada Nickel, they're going to power their fleet with hydrogen. Using natural gas to create hydrogen and sequestering the CO2 in serpentine.' That brand is underscored right now by a dramatic dip in critical mineral prices. Pirie says he sees that as cyclical. 'The juniors are the first ones to feel any price weakness. And of course, there's no price weakness in gold. So, anybody that's working in the

Example 2
Similarity: 0.1182
Article ID: 71
Excerpt:
Ottawa ' late to the critical minerals party ' but attending nonetheless Is Canada in the game or watching from the stands? With some of the world's largest undeveloped mineral deposits, Canada is poised to play a major role on the critical mineral stage. But that role rises and falls on political winds. One federal cabinet minister is at the center of it all. Canada plans to boost its energy security by slashing the time it takes to develop new critical mineral mines by nearly a decade with improved permitting processes, federal Energy and Natural Resources Minister Jonathan Wilkinson told Reuters in February. Critical minerals underpin the modern economy, powering everything from smartphones to solar panels. As we pivot away from fossil fuels, their role becomes even more pivotal. Canada stands at the forefront of this crucial industry, already producing over 60 minerals and metals vital to our current needs and future ambitions. Remarkably, Canada leads the world in the production of several key minerals, including nickel, potash, aluminum, and uranium. Recognizing the strategic importance of these resources, the Canadian government has highlighted six minerals'lithium, graphite

Example 3
Similarity: 0.1176
Article ID: 52
Excerpt:
Ontario's Largest Lithium Resource The search for battery-grade minerals in northwestern Ontario continues to grow, wider, deeper, and it is all pointed in the right direction. Frontier Lithium, one of the largest land-package holders in the region, continues to expand pegmatite showings at its PAK Lithium Project. Imagine you're baking a cake. After baking, you sometimes get those big, chunky crystals of sugar that didn't dissolve properly. In the world of rocks, something similar happens, and those big 'crystals' are called pegmatites. Why do explorationists care about pegmatites? These chunky rock formations can be like a treasure chest. They often contain valuable minerals, including some that are used in batteries, like lithium. Lithium is a big deal because it's a key ingredient in batteries that power things like phones, laptops, and electric cars. As we move towards using more and more electric vehicles and renewable energy, the demand for lithium is skyrocketing. Pegmatites are like nature's treasure chests and finding them could mean discovering the crucial ingredients for the batteries of the future. Frontier Lithium announced results this Fall from four holes drilled on

Input article:
Imagine a big beautiful place called Ontario filled with shiny

Imagine a big, beautiful place called Ontario, filled with shiny rocks hidden deep underground. These aren't just any rocks—they are Super Rocks called critical minerals! These Super Rocks are like magic ingredients.

We need them to make all sorts of cool things, like the batteries that power electric cars so they can zoom around without making the air dirty, and the parts inside the computers and phones we use to play games and talk to our friends.

But here is the problem: those Super Rocks are buried very, very deep. To help get them out, the leaders in Ontario decided to give a special gift of $4 million to some very smart inventors. Think of it like giving a team of explorers a brand-new set of super-powered tools!

These inventors are using this money to build amazing machines that can: Dig deeper: Like giant, super-strong drills that can reach rocks way down low where nobody has ever looked before. Find hidden treasures: Using smart robots to find the best Super Rocks hiding in the dirt.

Make magic from leftovers: Even taking old piles of dirt from old mines and turning them into useful, shiny minerals. By doing this, Ontario is making sure we have everything we need right here at home, so we don't have to go far to find it.

It creates happy jobs for people who work in the mines, and it helps the whole world get the materials they need to build a cleaner, brighter future. So, thanks to these smart inventors and their new tools, Ontario is becoming a world-famous treasure chest, helping everyone build a better tomorrow!

Output:

# Conservative Local Draft

Imagine a big beautiful place called Ontario filled with shiny

Imagine a big, beautiful place called Ontario, filled with shiny rocks hidden deep underground. These aren't just any rocks—they are Super Rocks called critical minerals! These Super Rocks are like magic ingredients.

We need them to make all sorts of cool things, like the batteries that power electric cars so they can zoom around without making the air dirty, and the parts inside the computers and phones we use to play games and talk to our friends.

But here is the problem: those Super Rocks are buried very, very deep. To help get them out, the leaders in Ontario decided to give a special gift of $4 million to some very smart inventors. Think of it like giving a team of explorers a brand-new set of super-powered tools!

These inventors are using this money to build amazing machines that can: Dig deeper: Like giant, super-strong drills that can reach rocks way down low where nobody has ever looked before. Find hidden treasures: Using smart robots to find the best Super Rocks hiding in the dirt.

Make magic from leftovers: Even taking old piles of dirt from old mines and turning them into useful, shiny minerals. By doing this, Ontario is making sure we have everything we need right here at home, so we don't have to go far to find it.

It creates happy jobs for people who work in the mines, and it helps the whole world get the materials they need to build a cleaner, brighter future. So, thanks to these smart inventors and their new tools, Ontario is becoming a world-famous treasure chest, helping everyone build a better tomorrow!

# Scores

```json
{
  "input_kevin_score": 1.9,
  "draft_kevin_score": 1.9
}
```
