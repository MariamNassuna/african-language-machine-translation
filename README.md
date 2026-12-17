# English and Luganda machine translation

Mariam Nassuna · Makerere AI Lab mentorship · Weeks 5–8

I compared pretrained NLLB with bilingual and multilingual LoRA adaptations. Both improved on the baseline. The larger improvement was in Luganda to English, where bilingual adaptation gained **8.73 BLEU** on the same 510 test pairs.

## General test

| Model | English → Luganda BLEU | chrF++ | Luganda → English BLEU | chrF++ |
|---|---:|---:|---:|---:|
| Pretrained NLLB | 15.34 | 45.80 | 28.63 | 49.55 |
| Bilingual NLLB LoRA | 18.22 | 48.27 | 37.36 | 57.16 |
| Multilingual NLLB LoRA | 18.42 | 48.21 | 37.34 | 56.92 |

The adapted models differed by just 0.02 BLEU in the reverse direction. I did not estimate uncertainty in this experiment, so the scores do not establish a clear winner.

## Public maternal-answer test

On 229 pairs per direction, the highest Luganda-to-English BLEU came from multilingual NLLB (41.58), followed by bilingual NLLB (39.82) and multilingual Marian (34.53). In English to Luganda, bilingual NLLB led on BLEU (24.88), while the shared Marian checkpoint led on chrF++ (54.27). One multilingual NLLB output hit the generation limit.

Reference overlap cannot establish medical accuracy. The review covered 20 Luganda-to-English examples per model and no reverse-direction outputs. The two test sets differ in content and size, and training exposure varied across runs.

## Inspect the comparisons

Run `python3 compare.py` with Python 3. It reads [14 aggregate results](metrics.csv) from my Week 8 report and computes differences within each test and direction. BLEU measures word sequence overlap. chrF++ also captures character overlap. Both are reported as scores out of 100. A blank capped field means the count was unavailable.

This analysis uses saved scores. Training data, individual predictions, checkpoints and private health material are excluded. The [follow-up study](https://github.com/MariamNassuna/multilingual-lora-research) addresses the confounding effect of unequal training budgets.
