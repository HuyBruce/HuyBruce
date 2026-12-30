# Pham Gia Huy

I'm an IT student at HCMC University of Technology and Engineering, graduating in 2027. I build AI for Vietnamese text and documents, mostly with small models that fit on one laptop GPU. I like checking test data by hand and writing down what still fails.

Looking for an AI engineering internship. [Portfolio](https://phamgiahuy-genai.netlify.app) · [LinkedIn](https://www.linkedin.com/in/huy-bruce/)

## Reading Vietnamese receipts with a 2B model

[**vlm-receipt-extraction**](https://github.com/HuyBruce/vlm-receipt-extraction) turns a photo of a receipt into seller, date, time and total. I fine-tuned Qwen3-VL-2B with LoRA in 25 minutes on an RTX 4060 laptop.

<a href="https://github.com/HuyBruce/vlm-receipt-extraction#results">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/receipts-dark.svg">
    <img src="assets/receipts-light.svg" alt="Of 100 test receipts, 62 stayed right after fine-tuning, 25 were fixed, 6 became wrong and 7 were still wrong. Fully correct receipts went from 68 to 87.">
  </picture>
</a>

I checked all 100 test labels by hand and found mistakes in 24 of them. Four of the six new errors come from one typo in the training labels, which the model learned and now repeats.

## More work

**[AgentContent](https://github.com/anhnam26/AgentContentVietnamese)**, team of two. A local Qwen3 4B agent researches the news, writes a script, checks each line against its source and renders the video. I led the news corpus and evaluation data, and reviewed the app through tests and three pull requests. The model approved 18 lines in one test; when we read them ourselves, 13 were fully supported.

**[Vietnamese language model](https://github.com/HuyBruce/vietnamese-lm-pretraining)**, team project. A 110M-parameter model trained from scratch on 1.89 billion tokens. I built the corpus pipeline: filtering, near-duplicate removal, masking of personal data and checks for benchmark overlap across 2.97 million articles.

**[Vietnamese history QA](https://github.com/HuyBruce/vietnamese-history-qa)** answers from retrieved passages and shows the one it used. PhoBERT gets 66% exact match on a 100-question benchmark, with the passage already provided.

**[supabase-prelaunch-check](https://github.com/HuyBruce/supabase-prelaunch-check)** is a small command-line tool that looks for leaked keys and publicly readable tables before a Supabase app goes live.

## Working on now

- Finding wrong training labels in the receipt data, so the model stops learning typos.
- Measuring how many false sentences an LLM fact-checker catches in Vietnamese news.
