<!--
## Resumen
- Tarea: N4 y aplicación de las clases (T1).
- Qué hice: integré M5, la auditoría H5/H6, contexto H1-H3, y los métodos de clase; corregí denominadores, tablas, citas, cambios del plan y AI disclosure.
- Dato clave: H1 32/27,251 (0.12%) frente a 52/11,172 (0.47%), φ = .034; con repetidas 376/14,318 (2.63%). Fuente: analisis/resultados.md y analisis/repeticion.md.
- Cómo lo revisé: contrasté cifras y resultados con la reproducción independiente, recalculé tasas, revisé las correcciones H6, fuentes y feedback, y consulté las transcripciones y materiales de Canvas. El PR identifica clases y momentos.
- Qué NO pude confirmar: H9/M6 (comparación con Claude), M7 (emoción y discrepancias estrellas/texto), maquetación APA del documento final y fechas intermedias; algunos DOI no abrieron por el resolvedor, se conservan las fichas y textos alternativos de fuentes.md. No hay validación humana independiente.
- Decisión para Jaime: revisar las referencias a clase, completar las 2 secciones pendientes cuando se publiquen H9/M6 y M7, y autorizar el cierre antes de entregar.
-->

# When ChatGPT Introduced Ads: What Google Play Reviews Can and Cannot Tell OpenAI

Nessim Betesh, Jaime Fridzon, Mark Benzaquen, and Henry Kafif

Yeshiva University, Sy Syms School of Business

IDS 2621-361: Applied Research

Professor David Fogarty

January 4, 2027

*Working draft for team review. Results from M5 are incorporated; comparison with Claude and analysis of emotion remain pending. The team will review the final version before submission.*

## Executive Summary

Among 1- and 2-star Google Play reviews of ChatGPT, the share classified as complaints about ads increased from 0.12% to 0.47% after the U.S. advertising test began on February 9, 2026. The increase was 0.35 percentage points, with a small effect (φ = .034). Including repeated reviews raised the later estimate to 2.63%. Average stars barely changed, from 4.48 to 4.47. OpenAI should monitor ad complaints separately from other complaints and test an ad-free Go option before changing the plan for everyone. These results describe reviews, not all users or the causal effect of seeing ads.

## Introduction and Business Problem

ChatGPT began testing ads in the United States on February 9, 2026, among signed-in adults on Free and Go (OpenAI, 2026b). Go cost $8 a month in the U.S. (Perez, 2026a). Advertising helps fund access, but the product team must decide whether to keep ads in Go, how to show them, and how to monitor customer response.

A nearly unchanged rating is a symptom, not an answer to whether ads threaten trust, engagement, and retention. Stars combine several kinds of complaints and can be distorted by repeated text. We study the content of reviews, not just their ratings. The unit is a review, not a person or subscription.

## Literature Review

Goli et al. (2025) studied nearly 35 million Pandora listeners in a randomized field experiment. More ads reduced listening but increased the likelihood of an ad-free subscription. The trade-off between advertising revenue and engagement matters to OpenAI, although audio ads and Pandora's prices differ from ChatGPT. Xia et al. (2004) explain that price fairness depends on comparisons with a reference transaction. Go customers may compare what they receive with free access or with the experience they paid for before.

Tang et al. (2025) studied 179 people using an experimental chatbot containing advertisements in responses. Some noticed products without recognizing the advertising. ChatGPT's labeled ads are separated from its answers (OpenAI, 2026b), but a lack of complaints does not prove acceptance. Gao et al. (2022) classified ad issues across 32 apps and identified amount and frequency as common concerns among reviews with ad issues. Gui et al. (2015) studied the technical costs of mobile ads and negative app reviews. These findings motivate H1, while the value of an ad-free experience and price fairness motivate H2.

Hu et al. (2017) describe self-selection in product acquisition and review posting. Reviews do not represent all customers. He et al. (2022) documented incentivized positive reviews on Amazon; their findings do not prove manipulation here. Kozinets (2002) supports studying naturally occurring online comments while protecting authors. We use structured content analysis, not full netnography, because we did not participate in or study a community in depth.

## Research Objectives and Hypotheses

Our objectives are to:

1. Compare the share of low ratings that complain about ads before and after the test.
2. Distinguish complaints about ads, praise for no ads, willingness to accept ads, and unrelated mentions.
3. Describe whether reviewers complaining about ads explicitly say they pay, as an exploratory question.
4. Measure how repeated reviews influence the conclusion.

**H1.** On or after February 9, 2026, a greater proportion of 1- and 2-star reviews complain about ads in ChatGPT.

**H2.** Among reviews discussing ads in ChatGPT, a smaller proportion praise the absence of ads on or after February 9, 2026.

**RQ1.** How much does the estimated change in ad complaints depend on including repeated reviews?

Payment remains exploratory because the dataset has no subscription field. H1 and H2 were informed by the keyword pilot; they were not registered independently before looking at the data.

## Method

### Research Design and Data

We used mixed methods: we coded existing review text and then counted categories and tested differences between periods. The qualitative findings determine what we count, turning the codes into themes such as problems with the product, value for money, and attitudes toward ads. Reviewers wrote without being prompted by us, allowing unobtrusive observation of what they posted, but not why they wrote it, whether they saw an ad, or what they did next.

The secondary source is Kumar's (2026) Kaggle dataset, Version 814, covering reviews through December 23, 2026. The source gives us text, ratings, dates, and app versions, but not country, verified exposure, language labels, or subscription plan. We checked its provenance, completeness, repeated IDs and unusual text before making comparisons. We retained the first stored record per review ID (the latest version in the dataset) and removed records without text. We applied the same date window (January 1, 2025 to December 23, 2026) and minimum 5-word rule to both periods. Table 1 shows the resulting frame.

**Table 1**

*Sample Construction*

| Stage | Reviews |
|---|---:|
| Original dataset rows | 1,278,681 |
| Unique review IDs | 1,267,390 |
| Unique reviews with text | 1,267,368 |
| Reviews within study dates | 954,666 |
| Reviews with at least 5 words | 263,314 |
| Flagged by repeated-sentence rule | 3,312 |
| Primary analysis frame | 260,002 |
| Before February 9, 2026 | 188,965 |
| On or after February 9, 2026 | 71,037 |

*Note.* We calculated the counts from Kumar (2026), Version 814. They are not counts of unique people. See the pilot and its independent verification.

### Repeated Reviews and Data Quality

We flagged a review if a sentence of at least 5 words occurred in at least 20 reviews in the same month. Of 3,302 August 2026 reviews of all lengths, 3,146 met the rule, all with 1 star. Only 156 remained before the minimum length rule. Of 166 flagged reviews in April and June 2025, 148 had 5 stars. A flag does not prove a review is false. We report both estimates and test alternate thresholds; Mark's pilot reproduction agreed with the counts.

### Sampling and Recruitment

Our population is Google Play reviews of ChatGPT during the study period; the accessible dataset does not cover every review. We recruited no participants. We selected all 551 original keyword matches and randomly sampled 400 low ratings not matching the original terms (200 per period). Verification found 154 additional matches from singular “ad” and “no adds,” so we classified 705 candidates plus 400 random low ratings, totaling 1,105.

The groups have different selection probabilities. Keyword candidates capture rare ad complaints, while the random group describes other complaints and checks missed references. H1 uses all eligible low ratings (27,251 before, 11,172 after), not 1,105. H2 uses reviews discussing ChatGPT ads at any rating. With 200 random reviews per period, rare categories may be imprecise.

### Coding Instrument and Reliability

We coded 5 variables (Table 2), separating advertising complaints, general dissatisfaction, and price or usage limits. Praise for no ads is not a complaint; discussing price does not prove payment. Plus promotions and ads from other apps are unrelated. The main complaint is the most prominent, with ties assigned to the first. Emotion and action record what the reviewer expresses, not actual behavior. Ambiguous cases can be unclear.

**Table 2**

*Review Coding Categories*

| Variable | Categories |
|---|---|
| Ads | Complains; praises no ads; would accept ads for extra use; other context; not mentioned |
| Payment | Yes; no; not stated |
| Main complaint | Ads; price or limits; wrong answers; app failure; images; privacy or trust; other; none |
| Emotion | Angry; disappointed; feels cheated; worried; happy; none |
| Action | Leaves or uninstalls; switches to another AI; asks for change; none |

*Note.* We used an unclear code when we could not determine a label. Original streams retained supporting excerpts; the third model recorded labels and model information. The report does not reproduce identifying excerpts.

**Changes from the original plan.** We initially planned human coding for 651 reviews and AI coding for all 951, using AI labels for 300 random reviews only if an independent 100-review human agreement check passed. In practice Mark coded review 1, Claude coded the other 1,104 and ChatGPT coded all 1,105. The initial agreement check covered the first 100. It was almost entirely AI-to-AI (Table 3); Claude inadvertently saw dates and ratings for reviews 1–4. Payment agreement was below .70, so we clarified how to code nonpayment, ads from other apps, and Plus promotions for reviews 101–1105. The first 100 labels were retained for the audit.

**Table 3**

*Initial Coding Agreement Across 100 Reviews*

| Code | Agreement | Cohen's κ |
|---|---:|---:|
| Ads | 96% | .93 |
| Payment | 97% | .66 |
| Main complaint | 98% | .96 |
| Emotion | 94% | .88 |
| Action | 97% | .89 |

*Note.* Calculated before adjudication. There were 18 differing values. This was not a human reliability test.

The coding streams used the same text and rules without seeing each other's labels. We measured original agreement, then used Gemini (Google, Neon with high reasoning) to independently code the 331 differing reviews without revealing original codes, dates, or ratings. We retained majority labels per variable and used unclear when all 3 differed. We kept the original labels and disagreements for audit. This scaled coding, but the planned independent human check was canceled; consistency does not establish accuracy.

### Statistical Analysis

H1 compares the share of eligible low ratings coded as ad complaints. H2 compares praise for no ads among reviews actually discussing ChatGPT ads, excluding unrelated mentions, no mention and unclear cases. Both use 2-by-2 chi-square tests; we report counts, proportions, percentage-point differences, 95% confidence intervals (CIs), *p* values and phi (φ). Expected counts exceeded 5 in both main tests and the 7-category analysis of the random group. We report payment descriptively when fewer than 20 reviews say they pay. RQ1 compares the same H1 outcome with flagged reviews retained. Claude and Gemini coded 10 phrase variants shared by the 324 August ad mentions; we counted reviews represented by each phrase rather than pretending to code 324 texts independently.

We checked each coder separately, the original 551 candidates, repetition thresholds of 10 and 50, exclusion of February 28 to March 18, and a pre-period ending January 15. We checked random reviews for missed ad references. Claude is the chosen external comparison; both apps need equivalent dates, filters and keywords.

## Results

### Why the Average Rating and Keywords Are Not Enough

Across reviews of all lengths in the study window, including repeats, mean stars changed from 4.48 to 4.47. Figure 1 shows that August was unusual. In the keyword pilot, the expanded search found 0.32% of low ratings before and 0.64% after (2.77% after with flagged reviews included). These are mentions, not coded ad complaints. Even genuine praise for having no ads can contain the same keyword. The text coding corrects this measurement problem.

**Figure 1**

*Monthly Average Ratings With and Without Repeated Reviews*

![Monthly average ratings showing the unusually low August score and the value after filtering](../analisis/graficos/estrellas-por-mes.png)

*Note.* Calculated from Kumar (2026), Version 814. The August marker shows the average after filtering. The study cannot establish the source of the repeated wording.

### H1, H2, and RQ1

Table 4 presents the main results. The tests were reproduced independently from the original coding streams and dataset.

**Table 4**

*Main Results Before and On or After February 9, 2026*

| Outcome | Before | After | Difference (pp), 95% CI | χ² | φ |
|---|---:|---:|---:|---:|---:|
| H1: ad complaints among low ratings, cleaned | 32/27,251 (0.12%) | 52/11,172 (0.47%) | +0.35 [0.22, 0.48] | 44.0 | .034 |
| RQ1: same outcome, including flagged reviews | 32/27,259 (0.12%) | 376/14,318 (2.63%) | +2.51 [2.24, 2.77] | 608.0 | .121 |
| H2: praise for no ads among relevant ad reviews | 299/368 (81.25%) | 75/158 (47.47%) | −33.78 [−42.53, −25.03] | 61.4 | .342 |

*Note.* All tests have 1 degree of freedom and *p* < .001. Sample sizes are 38,423, 41,577, and 526, respectively. Differences are in percentage points. The last row has a different denominator and includes all star ratings.

**H1.** The result supports the predicted direction, but the increase is small: about 4 times the starting rate, yet fewer than 1 in 200 low ratings complained about ads afterward. The significant *p* value alone does not show that the change is large, much less that ads caused it. Of the 32 complaints before the official launch, some refer to the January announcement and some cannot be linked to known exposure.

**H2.** Praise for having no ads declined from 81.25% to 47.47% among reviews discussing ChatGPT ads. The finding supports H2 and has a larger association than H1, but concerns the selected subset of ad-related reviews, not general customer satisfaction.

**RQ1.** With flagged text retained, the later complaint rate is 2.63%, or 2.16 percentage points above the cleaned later rate of 0.47%. The before-to-after difference becomes 2.51 points instead of 0.35. The 324 additional complaints share 10 classified phrase variants; they may not be independent. Treat this test as a sensitivity estimate, not evidence of 324 independent experiences. The direction holds with both filters, but the business interpretation changes substantially.

### Reliability and Robustness

Table 5 shows the agreement between the original coding streams, before Gemini resolved disagreements.

**Table 5**

*Full Coding Agreement Before Adjudication (1,105 Reviews)*

| Variable | Agreement | Cohen's κ | Differences | No majority |
|---|---:|---:|---:|---:|
| Ads | 95.8% | .94 | 46 | 2 |
| Payment | 97.3% | .82 | 30 | 0 |
| Main complaint | 91.7% | .89 | 92 | 17 |
| Emotion | 81.4% | .73 | 206 | 25 |
| Action | 97.0% | .90 | 33 | 1 |

*Note.* Gemini agreed with Claude on 216 of 407 differing values and ChatGPT on 146; 45 had no majority. Agreement was calculated before resolving differences. No human sample validated the labels.

Both hypotheses held with each coder and the original matches. Excluding February 28 to March 18 gave H1 rates of 0.12% and 0.48%; ending the earlier period January 15 gave 0.10% and 0.47%. At repetition thresholds of 10 and 20 the later rate was 0.47%; at 50 it was 1.18%. One random review contained a missed ad reference (would accept ads); 21 ads labels were unclear overall.

The direction is not dependent on a single model or keyword rule, but the size of the increase depends on handling repeated text. Emotion had the most disagreements, so agreement on ads does not guarantee accurate sentiment measurement.

### What Else Reviewers Complain About

Among 705 keyword candidates at any rating, 130 were classified as advertising complaints (54 before and 76 after); 84 were low ratings counted for H1. Table 6 shows that payment is rarely clear.

**Table 6**

*Self-Reported Payment Among Ad Complaints at Any Rating*

| Payment | Before | After |
|---|---:|---:|
| Says they pay | 2 | 11 |
| Says they do not pay | 2 | 3 |
| Not stated | 50 | 62 |
| Total | 54 | 76 |

*Note.* These counts include all 130 classified ad complaints, not only low ratings.

Only 13 say they pay. We do not know how many pay for Go or how many subscribers saw ads; we cannot estimate a Go complaint rate. This is descriptive, not proof that the paid plan is failing.

In the random group, 14 unclear complaints were excluded. Among the 386 remaining low ratings, the overall complaint mix changed, χ²(6, *N* = 386) = 18.4, *p* = .005, Cramér's *V* = .218. Wrong-answer complaints rose from 28/197 (14.21%) to 45/189 (23.81%); app failures accounted for 58/197 (29.44%) and 45/189 (23.81%). Price or limits accounted for 20/197 (10.15%) and 26/189 (13.76%). These are descriptive category changes within the random group, not separate significant tests. The result shows why OpenAI needs different complaint categories rather than treating every low rating as a reaction to ads.

[M7: Add verified emotion-by-complaint results and star/text mismatch counts, with the analysis sample, expected cell counts, test and effect size if justified. Do not infer emotions from stars.]

### Timing and External Comparison

The August pattern began before OpenAI's August 11 update about international expansion; 2,003 of 3,146 flagged August reviews were dated before that update, with the peak on August 6. We could not establish who produced the repeated wording or why. OpenAI had announced the proposed test on January 16 (OpenAI, 2026a). Other product changes and controversies coincided with the launch, including reports of uninstalls after the Department of Defense agreement (Perez, 2026b). The sensitivity checks reduce dependence on those windows but cannot isolate causes.

We found no single comparable Google Play dataset covering the full ChatGPT study period for an ad-free AI app. A shorter common window with Claude can still provide context, using equivalent inclusion and keyword rules. [H9/M6: Insert verified comparative counts, dates, sources, and limitations using the matched window when Henry and Mark complete the analysis. This is a comparison, not a randomized control group.]

## Project Milestones

We prepared the data and ran the keyword pilot, refined the instrument, coded and measured agreement, resolved disagreements, and compared periods. Independent review and report and presentation preparation followed. The final presentation and report are due January 4, 2027.

## Ethics, Validity, and Limitations

We used existing reviews, not synthetic respondents or generated reviews. AI labels measure actual text, not new observations. Public access is not consent: we omit usernames, mask identifiers and links, paraphrase examples, and do not identify or accuse reviewers. Masking may miss information in free text.

Users who post reviews self-select. The dataset omits some dates (157 of 722 study days have no reviews), and excluding fewer than 5 words loses some feedback. Review counts are not user counts. Our result describes the accessible reviews; it does not estimate an ad complaint rate for all Android users, Go subscribers, or people who saw an ad. The U.S. start date is not an individual exposure measure because country and ad exposure are missing. Other simultaneous changes are possible explanations.

The AIs may share biases, miss cultural context, misunderstand sarcasm or agree on incorrect labels. Kappa and independent computation show consistency, not validity. One human-coded review is not a validation sample. A separate blinded human-coded sample would be needed to measure accuracy.

We triangulate ratings, coded text, sensitivity checks and other company cases, but these do not replace randomized exposure or behavioral data. The repeated-text rule is imperfect. We cannot measure revenue, impressions, retention, trust directly or Go cancellations. Our findings describe an association, not causation.

## Managerial Implications and Recommendations

We recommend monitoring the test rather than changing ads across Go based only on our study.

1. **Monitor complaints, not only stars.** Track the share of low ratings that complain about ads, showing counts, rates and versions with and without repeated text. Investigate bursts and separate ad complaints from app failures, wrong answers, and pricing or limits. The small cleaned H1 effect and the 2.63% unfiltered estimate make both measures important.
2. **Protect choice and trust for paying customers.** Disney+ offered existing subscribers a choice of plan; Prime Video added ads to the existing experience with a paid way to avoid them (Amazon Staff, 2023; The Walt Disney Company, 2022). Their business models differ from ChatGPT, so these are examples of design choices, not controls. OpenAI should clearly describe what Go includes, label sponsored content, and keep it separate from answers. Track new Go subscribers separately from existing customers. The fall in praise for no ads and the exploratory payment counts justify testing this option, not assuming all subscribers reject ads.
3. **Test the trade-off with real behavior.** Randomly assign comparable eligible Go users to an ad-free option and the existing ad experience, with appropriate consent and safeguards. Measure cancellation, engagement, satisfaction and total revenue per account. Monitor Free and Go separately. This proposed experiment would give a causal basis for decisions that review data cannot provide.

## Conclusion

After the test started, ad complaints among low ratings rose from 0.12% to 0.47%, an increase of 0.35 percentage points. Praise for the absence of ads also fell among relevant mentions. Repeated text raised the later estimate to 2.63%, showing why ratings and unfiltered text can mislead. OpenAI should track separate ad complaints and test an ad-free Go option; the study does not establish that ads caused the change or represent all users.

## AI Use Disclosure

We used Claude and ChatGPT to develop the research workflow, review sources, write and check code, classify reviews, and prepare the report. Claude Opus 5.6 and ChatGPT (GPT-6.2) supplied the original coding streams after Mark manually coded review 1. Gemini (Google, Neon with high reasoning) resolved disagreements. Of 407 differing values, Gemini agreed with Claude on 216 and ChatGPT on 146; 45 had no majority. We used Codex to independently reconstruct the analysis, check sources, review the report, and prepare presentation materials. ChatGPT also helped integrate the course materials and the verified final results into this draft. We changed the original plan from human validation to 2 AI coding streams with a third AI for disagreements; no independent human sample checked the final labels. The repository documents contributions and methods. The group is responsible for reviewing the report and verifying claims before submission.

## References

Amazon Staff. (2023, September 22). *An update on Prime Video*. About Amazon. https://www.aboutamazon.com/news/entertainment/prime-video-update-announces-limited-ads

Gao, C., Zeng, J., Lo, D., Xia, X., King, I., & Lyu, M. R. (2022). Understanding in-app advertising issues based on large scale app review analysis. *Information and Software Technology, 142*, Article 106741. https://doi.org/10.1016/j.infsof.2021.106741

Goli, A., Huang, J., Reiley, D., & Riabov, N. M. (2025). Measuring consumer sensitivity to audio advertising: A long-run field experiment on Pandora internet radio. *Quantitative Marketing and Economics, 23*(3), 347–377. https://doi.org/10.1007/s11129-025-09294-7

Gui, J., McIlroy, S., Nagappan, M., & Halfond, W. G. J. (2015). Truth in advertising: The hidden cost of mobile ads for software developers. In *2015 IEEE/ACM 37th IEEE International Conference on Software Engineering* (Vol. 1, pp. 100–110). IEEE. https://doi.org/10.1109/ICSE.2015.32

He, S., Hollenbeck, B., & Proserpio, D. (2022). The market for fake reviews. *Marketing Science, 41*(5), 896–921. https://doi.org/10.1287/mksc.2022.1353

Hu, N., Pavlou, P. A., & Zhang, J. (2017). On self-selection biases in online product reviews. *MIS Quarterly, 41*(2), 449–471. https://doi.org/10.25300/MISQ/2017/41.2.06

Kozinets, R. V. (2002). The field behind the screen: Using netnography for marketing research in online communities. *Journal of Marketing Research, 39*(1), 61–72. https://doi.org/10.1509/jmkr.39.1.61.18935

Kumar, A. (2026). *ChatGPT reviews [Daily updated]* (Version 814) [Data set]. Kaggle. https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated

OpenAI. (2026a, January 16). *Our approach to advertising and expanding access to ChatGPT*. https://openai.com/index/our-approach-to-advertising-and-expanding-access/

OpenAI. (2026b, August 11). *Testing ads in ChatGPT*. https://openai.com/index/testing-ads-in-chatgpt/

Perez, S. (2026a, February 9). *ChatGPT rolls out ads*. TechCrunch. https://techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/

Perez, S. (2026b, March 2). *ChatGPT uninstalls surged by 295% after DoD deal*. TechCrunch. https://techcrunch.com/2026/03/02/chatgpt-uninstalls-surged-by-295-after-dod-deal/

Tang, B. J., Sun, K., Curran, N. T., Schaub, F., & Shin, K. G. (2025). Ads that talk back: Implications and perceptions of injecting personalized advertising into LLM chatbots. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies, 9*(4), Article 213. https://doi.org/10.1145/3770640

The Walt Disney Company. (2022, December 8). *Ad-supported Disney+ plan now available in the U.S. with more than 100 advertisers across all major categories at launch* [Press release]. https://thewaltdisneycompany.com/press-releases/ad-supported-disney-plan-now-available-in-the-u-s-with-more-than-100-advertisers-across-all-major-categories-at-launch/

Xia, L., Monroe, K. B., & Cox, J. L. (2004). The price is unfair! A conceptual framework of price fairness perceptions. *Journal of Marketing, 68*(4), 1–15. https://doi.org/10.1509/jmkg.68.4.1.42733
