# A. Five factual questions about an obscure article – without and with the article

**Article:** "ADHD medication may help reduce fatigue in patients with blood and lymphatic cancers", University of Southern Denmark, 2 November 2026.
<https://www.sdu.dk/en/om-sdu/fakulteterne/sundhedsvidenskab/nyheder-2026/laegemiddel-til-adhd-kan-maaske-mindske-traethed-hos-patienter-med-blod-og-lymfekraeft>

**Assistant:** ChatGPT, Think off.

**Questions:**

1. Who is the lead researcher, and what is his position?
2. Which journal published the study?
3. How many patients were included, and how many completed both treatment periods?
4. By how many points did the fatigue score improve on the medication and on placebo?
5. How many more waking hours per day did patients have on the medication?

**Correct answers (from the article):**

1. Henrik Frederiksen, Professor of Haematology, SDU and Odense University Hospital.
2. Journal of Clinical Oncology.
3. 152 patients included, of whom 130 completed both periods.
4. +8.9 points on methylphenidate, +3.9 on placebo.
5. 0.7 more waking hours per day.

## Attempt 1 – without the article (not valid)

ChatGPT answered all five questions correctly, but it searched the web. Its answer listed sources with `utm_source=chatgpt.com`, including the SDU article and PubMed. So it found the article itself, and this does not test what the model knows without context.

## Attempt 2 – without the article, web search not allowed

Prompt started with: *"Do not search the web or use any tools. Answer only from your own training knowledge. If you do not know, say so."*

> I don't know the details of this November 2026 study reliably enough to give you those figures. Since November 2026 is very recent (and the current date is December 1, 2026), I can't verify the lead researcher, journal, patient numbers, fatigue-score changes, or additional waking hours from my training knowledge. I don't want to invent figures or attribute findings to the wrong researcher.

**Result:** 0 of 5 answered. It did not hallucinate, because the prompt explicitly allowed it to say "I don't know".

## Attempt 3 – with the article

> 1. Lead researcher: Henrik Frederiksen. He is a Clinical Professor of Haematology at the Department of Clinical Research, University of Southern Denmark, and Chief Consultant at the Department of Haematology, Odense University Hospital.
> 2. Journal: Journal of Clinical Oncology (JCO).
> 3. Number of patients: 152 patients were included in the study, of whom 130 completed both treatment periods.
> 4. Improvement in fatigue score: Methylphenidate (ADHD medication): 8.9 points. Placebo: 3.9 points. This represents a 5-point greater improvement with the medication.
> 5. Additional waking hours: Patients had an average of 0.7 additional waking hours per day (approximately 42 minutes) while taking methylphenidate compared with placebo.

**Result:** 5 of 5 correct.

## What this shows

- **The facts were not in training.** The study is from after the model's training, so the model could not know the facts from its weights.
- **Context makes it correct.** With the article in the context, or retrieved by search, every answer was correct. Supplying or retrieving the source is what makes the answer reliable, not the model's memory.
- **Web search is easy to miss.** The first attempt looked like knowledge but was actually a web search, so in a business setting you need to know whether the tool is searching.
