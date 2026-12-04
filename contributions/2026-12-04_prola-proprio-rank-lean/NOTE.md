# ProLA: Proprioception-Aware Low-Rank Adaptation for Vision-Language-Action Models: Constructive Lean 4 Universal proprioceptive-LoRA dominance proving for square VLA projections of width `1 <= d` and rank `2 * r < d`, low-rank adaptation `(d + d) * r` uses strictly fewer trainable parameters than dense fine-tuning `d * d` (`(d + d) * r < d * d`)

- **Original Paper:** Josep Marques, Aecheon Jung, Woohyeok Bang, Soyun Choi, Seunggyu Kim, Taekyung Kim, [arXiv:2612.01526](https://arxiv.org/abs/2612.01526)
- **Date (UTC):** 2026-12-04T09:45:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f4c7b467d3dc44c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prola_proprio_rank.py`](src/verify_prola_proprio_rank.py), [`lean/ProlaProprioRank.lean`](lean/ProlaProprioRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Josep Marques, Aecheon Jung, Woohyeok Bang, Soyun Choi, Seunggyu Kim, Taekyung Kim ([arXiv:2612.01526](https://arxiv.org/abs/2612.01526), *ProLA: Proprioception-Aware Low-Rank Adaptation for Vision-Language-Action Models*) study ProLA: Proprioception-Aware Low-Rank Adaptation for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal proprioceptive-LoRA dominance proving for square VLA projections of width `1 <= d` and rank `2 * r < d`, low-rank adaptation `(d + d) * r` uses strictly fewer trainable parameters than dense fine-tuning `d * d` (`(d + d) * r < d * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ProLA Proprioception-Aware Low-Rank VLA Parameter Dominance) (Python `0/0/0`, `8f4c7b467d3dc44c`):** exact-Q/integer verification.
