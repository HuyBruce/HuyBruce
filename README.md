### I teach small models to read Vietnamese.

IT student at HCMUTE, graduating in 2027. Looking for an AI engineering internship.<br>
[Portfolio](https://phamgiahuy-genai.netlify.app) · [LinkedIn](https://www.linkedin.com/in/huy-bruce/)

<a href="https://github.com/HuyBruce/vlm-receipt-extraction">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/reading-dark.svg">
    <img src="assets/reading-light.svg" width="100%" alt="A sample receipt from a made-up shop, TẠP HOÁ BRUCE, next to what the model read. Date 30/12/2026, time 19:42 and total 128500 are correct. The seller came out as TẬP HOÁ ĐƠN BRUCE, two words wrong, with the lowest confidence, 0.827.">
  </picture>
</a>

This is real output from [my fine-tuned 2B model](https://github.com/HuyBruce/vlm-receipt-extraction) on a receipt I made up, mistake included. On 100 real receipts it gets all four fields right on 87, up from 68 before fine-tuning. Training took 25 minutes on a laptop.

With a teammate I also built [AgentContent](https://github.com/anhnam26/AgentContentVietnamese), a local agent that researches Vietnamese news, writes a script, checks each line against its source and renders the video.
