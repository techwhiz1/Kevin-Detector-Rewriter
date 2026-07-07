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
Similarity: 0.1314
Article ID: 1
Excerpt:
Goldcorp's Borden Gold 'The Mine of the Future Goldcorp's newest Canadian mine has a nickname that rolls off the tongue nicely, 'the mine of the future'. The company's Borden Lake Project, just east of the town of Chapleau, Ontario continues to draw attention as Goldcorp develops an environmentally sensitive, all-electric underground gold mine. That objective, already underway, effectively means the mine of the future is actually the mine of today. That respect for the environment played a major role in talks with the region's Indigenous stakeholders. In June, the company announced the successful signing of three Impacts and Benefits Agreements (IBA's) with local First Nations groups including Brunswick House First Nation (BHFN), Chapleau Cree First Nation (CCFN), and Chapleau Ojibwe First Nation (COFN). Those agreements in mid-2018 with respect to the development and operation of the Borden Gold project are a major milestone for all parties. Goldcorp now has collaborative agreements in place with 26 First Nations which assert Aboriginal and treaty rights in the vicinity of its operations in Canada. Under the agreement, Goldcorp recognizes and respects the rights and interests thes

Example 2
Similarity: 0.1259
Article ID: 36
Excerpt:
If Ontario is now 'Open For Business', premier says yes! By: The pendulum of Ontario politics is swinging in a direction it hasn't seen for more than a decade and a half and the resource sector is keeping a close eye on its momentum. The 2018 election of a Conservative government led by Doug Ford put the brakes on what many in the mining and exploration sector feel was a race to investment obscurity. In an exclusive interview with Mining Life and Exploration News, premier Ford is adamant that the Ring of Fire is a priority for his government. 'We continue to move forward on the Ring of Fire,' he said. 'Significant progress has been made, including the environmental assessment led by two First Nations.' Ford raised eyebrows during the 2018 election campaign when he suggested he would hop on a bulldozer himself to kickstart the project. Under successive Liberal governments, Ontario's reputation as an attractive jurisdiction to conduct resource-based enterprise, especially mining, dwindled horrendously. Premier Ford instructed government bureaucrats to reverse the trend. 'At PDAC (Prospectors and Developers Association annual conference) this year, our government announced a mining wo

Example 3
Similarity: 0.1225
Article ID: 134
Excerpt:
Forging New Paths in Indigenous Economic Development through Mining Michael Fox, President of Indigenous Community Engagement (I.C.E.), delivered an impassioned speech at the CEN CAN Expo 2024, highlighting the transformation of Indigenous involvement in economic development, particularly within the mineral mining sector. His opening remarks painted a picture of Indigenous communities transitioning from being passive recipients of development to active participants and even equity holders in large-scale projects. From Self-Determination to Economic Empowerment Fox began by reflecting on the journey of Indigenous self-determination, a concept that has evolved from political and social issues in the 1980s and 1990s to today's focus on economic sovereignty. He pointed out that earlier discussions, particularly the Royal Commission on Aboriginal Peoples (RCAP) in the 1990s, overlooked economic development. But a pivotal report from RBC, titled The Cost of Doing Nothing, ignited conversations about the need for Indigenous communities to take an active role in shaping their economic futures. 'First-world governments with third-world economies'this just can't happen,' Fox asserted, emphas

Input article:
Mine builder looks due North (06/05)
By IAN ROSS North Bay mine builders Cementation Canada are teaming up with an Inuit development corporation in Canada’s Far North to form a new company.
 
North Bay mine builders Cementation Canada are teaming up with an Inuit development corporation in Canada’s Far North to form a new company.
 
Cementation inked a shareholder agreement in April with the Kitikmeot Corporation of Cambridge Bay, Nunavut, to form Kitikmeot Cementation Mining and Development (KCMD).
 
The new company was created specifically to market and carry out mine development in Nunavut and the Northwest Territories along with developing a skill set base for Northerners.
 
The partnership will provide training and eventual job opportunities for the Inuit of the Kitikmeot Region of Nunavut, while allowing Cementation to gain a permanent foothold in an area that is flourishing with diamond and gold exploration activity.
 
The Kitikmeot Corporation is a well-known Inuit development group that has established a number of other businesses that service and support mining companies.
 
Cementation Canada president Roy Slack becomes KCMD’s president with Kitikmeot’s Charlie Lyall being named the company’s CEO.
 
Their first project is an extension to the Diavik Diamond Mine near Yellowknife, Northwest Territories.
 
Cementation was recently awarded a two-year, $20 million contract to do underground work on the currently producing open pit mine.
 
Cementation will build an underground ramp to extract a bulk sample for continuous exploration of a kimberlite pipe and will build some development headings to further develop the ore body.
 
 
Slack says establishing training opportunities for the Kitikmeot Inuit helps his company in the short term but should benefit the entire mining industry in the long run once development work is finished and mine operations begin.
 
 
Cementation is working with Diavik and the Kitikmeot Inuit on various options including renovating some existing mine sites to establish them as full-fledged training facilities.
 
 
Funding arrangements for training between the parties have yet to be hammered out.
 
 
Kitikmeot Cementation will initially employ 40 to 50 people, a combination of experienced miners and supervisors with trainees.
 
 
Administrative support will be managed by the Cementation and Kitikmeot Corporations.
 
 
“The company itself will be focused on the site work,” says Slack.
 
 
Cementation is following a nationwide progressive trend of mining and forestry companies working with Native groups to extract natural resources while utilizing local labour.
 
 
Slack says in Nunavut and the Northwest Territories, mine owners realize it’s good corporate citizenship to include Native groups when working in environmentally sensitive areas and in dealing with cultural issues.
 
“It makes sense for the mine owners and for us in those sensitive areas to team up with a partner that can help us deal with those issues.”
 
 
While Cementation is working on a number of projects in Northern Ontario, including mine building and expansion projects at Goldcorp’s Red Lake Mine, and Falconbridge’s Kidd Creek expansion and Nickel Rim projects in Sudbury, none of them so far utilize Aboriginal labour, says Slack. He says that’s up to the client.
 
 
“We work with our clients closely and that’s something jointly determined. (We) talk to clients about the best way to engage local labour. It’s really on a project-by-project basis.”
 
 
Cementation first struck up a dialogue with Kitikmeot more than two years ago.
 
 
“When Diavik came up, we thought there might be chance to work together. It really came together nicely and we both have a very common vision of we want to do in the North.
 
 
“It’s more than just making money. They’re very interested in opportunities for their people and we’re interested in establishing a long-term basis in the North, not just doing a project and leaving.”
 
 
Slack regards Nunavut and the rest of Canada’s Far North as fertile exploration and development ground that holds great growth potential. Last year, 60 million acres were staked in Nunavut.
 
 
The exploration frenzy in the new territory is continuing this year with 1,137 permits issued to date.
 
 
Eighteen different companies applied for exploration permits this year with De Beers getting the most at 538, followed by BHP Billiton Diamond at 233 permits.
 
 
“That’s an area that booming right now and we see lots of opportunity in the North,” says Slack. Companies are finding diamonds, gold and sapphires, he says.
 
 
Nunavut officials blame a drop of almost 400 in the number of permits issued over 2004 on a lack of available ground.

Output:

# Conservative Local Draft

Mine builder looks due North 06 05 By IAN ROSS

Mine builder looks due North (06/05) By IAN ROSS North Bay mine builders Cementation Canada are teaming up with an Inuit development corporation in Canada’s Far North to form a new company.

North Bay mine builders Cementation Canada are teaming up with an Inuit development corporation in Canada’s Far North to form a new company. Cementation inked a shareholder agreement in April with the Kitikmeot Corporation of Cambridge Bay, Nunavut, to form Kitikmeot Cementation Mining and Development (KCMD).

The new company was created specifically to market and carry out mine development in Nunavut and the Northwest Territories along with developing a skill set base for Northerners.

The partnership will provide training and eventual job opportunities for the Inuit of the Kitikmeot Region of Nunavut, while allowing Cementation to gain a permanent foothold in an area that is flourishing with diamond and gold exploration activity.

The Kitikmeot Corporation is a well-known Inuit development group that has established a number of other businesses that service and support mining companies. Cementation Canada president Roy Slack becomes KCMD’s president with Kitikmeot’s Charlie Lyall being named the company’s CEO.

Their first project is an extension to the Diavik Diamond Mine near Yellowknife, Northwest Territories. Cementation was recently awarded a two-year, $20 million contract to do underground work on the currently producing open pit mine.

Cementation will build an underground ramp to extract a bulk sample for continuous exploration of a kimberlite pipe and will build some development headings to further develop the ore body.

Slack says establishing training opportunities for the Kitikmeot Inuit helps his company in the short term but should benefit the entire mining industry in the long run once development work is finished and mine operations begin.

Cementation is working with Diavik and the Kitikmeot Inuit on various options including renovating some existing mine sites to establish them as full-fledged training facilities. Funding arrangements for training between the parties have yet to be hammered out.

Kitikmeot Cementation will initially employ 40 to 50 people, a combination of experienced miners and supervisors with trainees. Administrative support will be managed by the Cementation and Kitikmeot Corporations. “The company itself will be focused on the site work,” says Slack.

Cementation is following a nationwide progressive trend of mining and forestry companies working with Native groups to extract natural resources while utilizing local labour.

Slack says in Nunavut and the Northwest Territories, mine owners realize it’s good corporate citizenship to include Native groups when working in environmentally sensitive areas and in dealing with cultural issues.

“It makes sense for the mine owners and for us in those sensitive areas to team up with a partner that can help us deal with those issues.” While Cementation is working on a number of projects in Northern Ontario, including mine building and expansion projects at Goldcorp’s Red Lake Mine, and Falconbridge’s Kidd Creek expansion and Nickel Rim projects in Sudbury, none of them so far utilize Aboriginal labour, says Slack.

He says that’s up to the client. “We work with our clients closely and that’s something jointly determined. (We) talk to clients about the best way to engage local labour. It’s really on a project-by-project basis.” Cementation first struck up a dialogue with Kitikmeot more than two years ago.

“When Diavik came up, we thought there might be chance to work together. It really came together nicely and we both have a very common vision of we want to do in the North. “It’s more than just making money.

They’re very interested in opportunities for their people and we’re interested in establishing a long-term basis in the North, not just doing a project and leaving.” Slack regards Nunavut and the rest of Canada’s Far North as fertile exploration and development ground that holds great growth potential.

Last year, 60 million acres were staked in Nunavut. The exploration frenzy in the new territory is continuing this year with 1,137 permits issued to date. Eighteen different companies applied for exploration permits this year with De Beers getting the most at 538, followed by BHP Billiton Diamond at 233 permits.

“That’s an area that booming right now and we see lots of opportunity in the North,” says Slack. Companies are finding diamonds, gold and sapphires, he says. Nunavut officials blame a drop of almost 400 in the number of permits issued over 2004 on a lack of available ground.

# Scores

```json
{
  "input_kevin_score": 77.87,
  "draft_kevin_score": 96.48
}
```
