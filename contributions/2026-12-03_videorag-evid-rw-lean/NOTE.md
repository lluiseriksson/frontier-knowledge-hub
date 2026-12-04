# Calibrating Answer Preferences with Evidence-Aware Rewardsin Video Retrieval-Augmented Generation: Constructive Lean 4 Universal retrieval-purity equivalence proving that among `K` retrieved video segments (`e <= K` ground-truth evidence), visually similar same-video distractors `K - e` vanish IFF every retrieved segment is true evidence (`e = K`)

- **Original Paper:** Jisu Shin, Yuho Lee, Taewon Yun, Seunghwan Bang, Hwanjun Song, [arXiv:2612.03246](https://arxiv.org/abs/2612.03246)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8512d3d4a4f1b516`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_videorag_evid_rw.py`](src/verify_videorag_evid_rw.py), [`lean/VideoragEvidRw.lean`](lean/VideoragEvidRw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jisu Shin, Yuho Lee, Taewon Yun, Seunghwan Bang, Hwanjun Song ([arXiv:2612.03246](https://arxiv.org/abs/2612.03246), *Calibrating Answer Preferences with Evidence-Aware Rewardsin Video Retrieval-Augmented Generation*) study Calibrating Answer Preferences with Evidence-Aware Rewardsin Video Retrieval-Augmented Generation.

## Our Verified Contribution

1. **Universal retrieval-purity equivalence proving that among `K` retrieved video segments (`e <= K` ground-truth evidence), visually similar same-video distractors `K - e` vanish IFF every retrieved segment is true evidence (`e = K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Video-RAG Evidence-vs-Distractor Retrieved-Segment Partition Equivalence) (Python `0/0/0`, `8512d3d4a4f1b516`):** exact-Q/integer verification.
