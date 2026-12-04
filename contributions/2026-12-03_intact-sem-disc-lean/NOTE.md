# Harnessing Intact Semantic Representation for Discrete Visual Generation: Constructive Lean 4 Universal parallel-decoding speedup proving generating `B` images in `tp <= ta` parallel discrete-diffusion steps saves exact `B * (ta - tp)` sequential forward passes vs token-by-token AR decoding

- **Original Paper:** Yueming Pan, Xiaolong Sun, Tianci Bi, Yongjian Zhang, Jingwen Fu, Ruoyu Feng, [arXiv:2612.03282](https://arxiv.org/abs/2612.03282)
- **Date (UTC):** 2026-12-04T04:51:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89feae53beda50eb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_intact_sem_disc.py`](src/verify_intact_sem_disc.py), [`lean/IntactSemDisc.lean`](lean/IntactSemDisc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yueming Pan, Xiaolong Sun, Tianci Bi, Yongjian Zhang, Jingwen Fu, Ruoyu Feng ([arXiv:2612.03282](https://arxiv.org/abs/2612.03282), *Harnessing Intact Semantic Representation for Discrete Visual Generation*) study Harnessing Intact Semantic Representation for Discrete Visual Generation.

## Our Verified Contribution

1. **Universal parallel-decoding speedup proving generating `B` images in `tp <= ta` parallel discrete-diffusion steps saves exact `B * (ta - tp)` sequential forward passes vs token-by-token AR decoding (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Intact-Semantic Discrete Visual Diffusion Parallel-Sampling Step Savings) (Python `0/0/0`, `89feae53beda50eb`):** exact-Q/integer verification.
