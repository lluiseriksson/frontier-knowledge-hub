# Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception: Constructive Lean 4 Universal Clutter-Clearance Progress Bound proving removing `nClr >= 1` occluding objects (`nClr + nRem = nInit`) strictly decreases remaining clutter `nRem < nInit ∧ nInit - nClr = nRem`

- **Original Paper:** Seung Hoon Jeong, Eric Minjun Kim, Hansol Ryu, Jeongho Noh, Ayoung Kim, [arXiv:2612.04919](https://arxiv.org/abs/2612.04919)
- **Date (UTC):** 2026-12-04T18:59:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a6dbc630a7bf778c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_postgrasp_clutt.py`](src/verify_postgrasp_clutt.py), [`lean/PostgraspClutt.lean`](lean/PostgraspClutt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seung Hoon Jeong, Eric Minjun Kim, Hansol Ryu, Jeongho Noh, Ayoung Kim ([arXiv:2612.04919](https://arxiv.org/abs/2612.04919), *Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception*) study Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception.

## Our Verified Contribution

1. **Universal Clutter-Clearance Progress Bound proving removing `nClr >= 1` occluding objects (`nClr + nRem = nInit`) strictly decreases remaining clutter `nRem < nInit ∧ nInit - nClr = nRem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Post-Grasp Cluttered-Scene Obstacle-Clearance Conservation Bound) (Python `0/0/0`, `a6dbc630a7bf778c`):** exact-Q/integer verification.
