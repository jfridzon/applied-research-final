<!-- Borrador del Homework 12. Solo Jaime lo edita. La version que se entrega es el Word que tiene el. -->
# Final Project Research Plan

On February 9, 2026, ChatGPT started showing ads in the United States to people on the free plan and on Go, which costs $8 a month (Perez, 2026a). Our project looks at what users said about ChatGPT before and after that day, using reviews that people already left on the Google Play Store. The decision we want to help with belongs to the product team at OpenAI, which has to decide if ads should stay in a plan that people pay for, and our population is people who use ChatGPT on Android and write reviews about it.

## Problem Definition

For a long time one of the things people liked about ChatGPT was that it had no ads. In the reviews from 2025, a lot of the ones that mention ads give 5 stars and thank the app for not having them. OpenAI needs ads to help pay for the free version, but to get that money it's taking away something that users were openly happy about. By October ads had reached 89 countries (Kay, 2026), so this decision keeps getting bigger.

The surface level problem is whether users like the ads, and almost nobody likes ads, so that answer doesn't help OpenAI decide anything. The real problem is that its own ratings can't tell it if the ads are costing it trust, and we found that they can be wrong in both directions. If you compare the average rating before and after the ads, it only went from 4.23 to 4.19 stars, so a manager who looks at that number would think nothing happened. But in August 2026 the average fell to 1.10 stars, and when we looked at those reviews, 3,146 out of 3,302 repeat the same sentences word for word, and 324 of those mention ads (see Appendix B). They look like they came from a template and not from real users, although we can't prove who wrote them, and it could also be a problem with the dataset. He et al. (2022) showed that fake reviews are bought and sold in large private groups on Facebook, so it wouldn't be strange. A company that didn't check could take the ads out because of customers who may not even exist.

The part we think matters the most is Go. Xia et al. (2004) say people judge if a price is fair by comparing it to something, and a person on Go pays every month and sees ads like someone who pays nothing. We also know ads can hurt and help the same company at the same time. Goli et al. (2025) ran an experiment with almost 35 million Pandora listeners, and the ones who got more ads listened less, but more of them also paid for the version without ads. So if the complaints come mostly from people who pay, OpenAI should take the ads out of Go first, and if they come from everyone, then the problem is how the ads are being shown. If there are very few real complaints, it can keep going and watch for changes. That's the value of the study, since any app that's thinking about adding ads would have the same question.

## Research Objectives and Hypotheses

We have 4 objectives:

1. Measure if the share of low star reviews that complain about ads changed after the ads started.
2. Find out what people actually mean when they mention ads, since some are complaining and others are happy that there aren't any.
3. See if the complaints come from people who say they pay for ChatGPT.
4. Measure how much the results change if the repeated reviews are left in.

Our 1st hypothesis (H1) is that after the ads started, a larger share of the low star reviews (1 or 2 stars) complain about ads in ChatGPT. The 2nd one (H2) is that out of the reviews that mention ads, a smaller share are praising ChatGPT for not having them. We also have a research question (RQ1), which is how different OpenAI's conclusion would be if nobody removed the repeated reviews.

We already did a first count using only keywords. Before the ads, 72 out of 27,251 low star reviews mentioned them (0.26%), and after it was 62 out of 11,172 (0.55%), χ²(1) = 19.3, *p* < .001. The share doubled, but it's still less than 1 in 100, so ads may not be what's making people angry. With the repeated reviews left in, it goes up to 2.70%, which is almost 5 times as much. Since we saw these numbers before writing the hypotheses, the real test for us is reading the reviews one by one, because a keyword also catches people who asked ChatGPT to design an ad. When Jaime asked you in class about results that go against the hypothesis, you said that you've still eliminated something, so if H1 is wrong we'll report it the same way.

## Proposed Methodology

We'll use mixed methods. The qualitative part is reading the reviews and coding what people say about ads, and the quantitative part is comparing those codes before and after February 9 with a chi-square test. The data comes from a public dataset on Kaggle (Kumar, 2026) with 1,278,681 reviews of ChatGPT from July 2023 to December 2026, and each one has the text, the stars, the date and the version of the app.

We chose data that already exists because the change already happened. If we did a survey now, people would have to remember how they felt about ChatGPT a year ago, and the reviews were written at that moment. Kozinets (2002) also says that studying what people write online is more natural than interviews or focus groups, because nobody is asking them anything. The weakness is that we can see what they complain about but we can't ask them why.

The biggest limitation is that we don't have a control group. Ads arrived in different countries at different times and the dataset doesn't say where each person is from, so some of the reviews in our "after" group are from people who hadn't seen an ad yet. That would make the change look smaller than it is. Other things also happened that year. On February 28, uninstalls in the U.S. went up 295% in 1 day after OpenAI's deal with the Department of Defense (Perez, 2026b), so we'll run everything again without the reviews from February 28 to March 18. Either way, what we find will be an association and not proof that the ads caused it. For that, OpenAI would have to choose at random which Go users see ads and compare how many cancel.

With this many reviews almost any difference comes out significant, so we'll report the effect size next to every *p* value. In our first count it was very small (phi = .02). There's also something the reviews can't show, which is that Tang et al. (2025) tested ads inside a chatbot with 179 people and they had trouble noticing the ads. So if few people complain, it doesn't mean they accepted them.

The reviews are public, but like you said in class, public is not consent. We took out the usernames before doing anything else, and in the report we'll paraphrase the reviews so nobody can be found.

## Sampling Plan

Our target population is people who use ChatGPT on Android and leave reviews in Google Play, which isn't the same as everyone who uses ChatGPT. Hu et al. (2017) explain that people with very good or very bad experiences are more likely to write a review, so the ones in the middle are missing. We'll use reviews from January 2025 to December 23, 2026, that have at least 5 words, because many of the shorter ones only say things like "good". After taking out the repeated ones we have 260,002 reviews, with 188,965 from before the ads and 71,037 from after.

From those we'll code 951. The first 551 are all the reviews that mention ads, and we'll read every one ourselves because H1 and H2 depend on them. The other 400 are low star reviews that don't mention ads, chosen at random with 200 from before and 200 from after, to see what people complain about instead and to check if our keywords missed someone. With 200 in each period the margin of error is about 7 points, so we'll see the main complaints but not small differences. We don't need to recruit anyone since the reviews already exist, and in our opinion this works better than 1 big random sample, because so few reviews mention ads.

## Research Instruments

Our instrument is a coding framework, and the full draft is in Appendix A. For each review we write down what it says about ads, if the person says they pay, what the main complaint is, what emotion they show and if they say they're leaving. The 1st code answers H1 and H2, and the 2nd one tells us about Go. Then we'll look at which codes show up together, for example if the people who pay and see ads are also the ones who say they feel cheated.

Whoever is coding only sees the text, without the date or the stars, so they can't guess if it's from before or after the ads. First, 2 of us will code the same 100 reviews separately and we'll measure how much we agree with Cohen's kappa. If it's under .70 we'll fix the definitions and do it again before coding the rest. An AI will also code all 951 with the same rules, and we'll use it for 300 of the random reviews only if it agrees with us on the other 100.

## Project Timeline

| Milestone | What we'll do | Finished when |
|---|---|---|
| Research preparation | Choose the topic, check the dataset and find the sources | You approve this plan or tell us what to change |
| Instrument development | Test the coding framework with 100 reviews | 2 people agree (kappa of .70) |
| Data collection | Code 651 reviews by hand, 300 with AI | Every review has its 5 codes |
| Data analysis | Chi-square for H1 and H2, with and without the repeated reviews | Another person on the team gets the same numbers |
| Report preparation | Write the report and make the charts | Your feedback is in it |
| Final presentation preparation | Make the slides and practice questions | The 4 of us can answer about any part, before January 4 |

## Feedback We're Looking For

There are 3 decisions where your opinion would help us the most. The first is if comparing before and after is enough without a control group, or if you would look for reviews of another AI app that has no ads to compare against. The second is the repeated reviews, since we plan to report the results with and without them and we don't know if you would just leave them out. The last one is Go. Not many people say in a review which plan they have, so we may end up with very few cases, and we want to know if you would keep that objective or make it smaller.

## Conclusion

We think the ratings by themselves would give OpenAI the wrong answer, either that nothing happened or that everyone hates the ads. What we can't tell yet is how many of the reviews that mention ads are real complaints, so that's what we'll do first.

## AI Use Disclosure

We used Claude (Anthropic) to go over the assignment and the class material, come up with topic options, find sources, write the code that cleaned the dataset and did the first counts, and draft this plan. The code and the results are saved so that every number here can be checked. For the academic articles, this plan only uses what's in their abstracts, and we'll read them in full before the final report.

## References

Goli, A., Huang, J., Reiley, D., & Riabov, N. M. (2025). Measuring consumer sensitivity to audio advertising: A long-run field experiment on Pandora internet radio. *Quantitative Marketing and Economics*, *23*(3), 347–377. https://doi.org/10.1007/s11129-025-09294-7

He, S., Hollenbeck, B., & Proserpio, D. (2022). The market for fake reviews. *Marketing Science*, *41*(5), 896–921. https://doi.org/10.1287/mksc.2022.1353

Hu, N., Pavlou, P. A., & Zhang, J. (2017). On self-selection biases in online product reviews. *MIS Quarterly*, *41*(2), 449–471. https://doi.org/10.25300/MISQ/2017/41.2.06

Kay, A. (2026, October 22). *OpenAI expands ChatGPT ads to 26 more countries, bringing availability to 89 markets*. gHacks. https://www.ghacks.net/2026/10/22/openai-expands-chatgpt-ads-to-26-more-countries-bringing-availability-to-89-markets/

Kozinets, R. V. (2002). The field behind the screen: Using netnography for marketing research in online communities. *Journal of Marketing Research*, *39*(1), 61–72. https://doi.org/10.1509/jmkr.39.1.61.18935

Kumar, A. (2026). *ChatGPT reviews [Daily updated]* [Data set]. Kaggle. https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated

Perez, S. (2026a, February 9). *ChatGPT rolls out ads*. TechCrunch. https://techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/

Perez, S. (2026b, March 2). *ChatGPT uninstalls surged by 295% after DoD deal*. TechCrunch. https://techcrunch.com/2026/03/02/chatgpt-uninstalls-surged-by-295-after-dod-deal/

Tang, B. J., Sun, K., Curran, N. T., Schaub, F., & Shin, K. G. (2025). *Ads that talk back: Implications and perceptions of injecting personalized advertising into LLM chatbots*. arXiv. https://doi.org/10.48550/arXiv.2409.15436

Xia, L., Monroe, K. B., & Cox, J. L. (2004). The price is unfair! A conceptual framework of price fairness perceptions. *Journal of Marketing*, *68*(4), 1–15. https://doi.org/10.1509/jmkg.68.4.1.42733

## Appendix A. Coding framework (draft)

| Code | Options | How to decide |
|---|---|---|
| 1. What it says about ads | A. Complains about ads in ChatGPT | The person saw ads in ChatGPT, or knows about them, and doesn't like it. Example: the app was better before it had ads. |
|  | B. Praises that there are no ads | Not having ads is a reason why they like it. Example: great app and no ads. |
|  | C. Would accept ads for something | They would watch ads to get more free use. Example: let me watch an ad to make another picture. |
|  | D. Ads about something else | They used ChatGPT to make an ad, saw an ad for ChatGPT in another app, or say "false advertising". |
|  | E. Doesn't mention ads | Use it for the 400 random reviews when it applies. |
| 2. Does the person pay? | Yes / No / Doesn't say | Only yes or no if the review says it. Don't guess. |
| 3. Main complaint | Ads / Price or limits / Wrong answers / App doesn't work / Images / Privacy or trust / Other / None | Choose only 1, the one that takes up most of the review. If 2 are equal, choose the first one mentioned. |
| 4. Emotion | Angry / Disappointed / Feels cheated / Worried / Happy / None | Use the words, capital letters and emojis. If it could be sarcasm, mark it in the notes. |
| 5. What they'll do | Leaves or uninstalls / Changes to another AI / Asks for a change / Nothing | Only if the review says it. |

## Appendix B

![Average stars by month](../analisis/graficos/estrellas-por-mes.png)
