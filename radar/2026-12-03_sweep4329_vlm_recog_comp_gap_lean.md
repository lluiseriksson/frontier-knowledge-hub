# Sweep #4329 — Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models: Constructive Lean 4 Universal compositional-gap audit proving whenever compositional spatial accuracy trails object-recognition accuracy (`aComp < aRec`), the unresolved compositional gap `aRec - aComp` is strictly positive (`1 <= aRec - aComp` and `aComp + (aRec - aComp) = aRec`) (`arXiv:2612.00896`)

- **Date (UTC):** 2026-12-04T12:05:35Z
- **Original author(s):** Minghong Wei, Pu Cao, Longteng Zhang, Qing Song, Lu Yang ([arXiv:2612.00896](https://arxiv.org/abs/2612.00896))
- **Contribution:** `contributions/2026-12-04_vlm-recog-comp-gap-lean` (#4226)
- **Verification:** Python `0/0/0` (`9f65b4174cac449e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal compositional-gap audit proving whenever compositional spatial accuracy trails object-recognition accuracy (`aComp < aRec`), the unresolved compositional gap `aRec - aComp` is strictly positive (`1 <= aRec - aComp` and `aComp + (aRec - aComp) = aRec`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VLM Spatial-Reasoning Recognition-vs-Compositional Gap Bound) (`0/0/0`):** exact arithmetic audit (`9f65b4174cac449e`).
