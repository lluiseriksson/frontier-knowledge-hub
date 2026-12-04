# Sweep #4950 — PDG-CORDIC: A Posit-Decode-Guided Low-Latency CORDIC for Activation Function: Constructive Lean 4 Universal CORDIC Stage-Skip Latency Bound proving skipping `sSkip >= 1` micro-rotation cycles via posit-regime decoding (`sPdg + sSkip = sFull`) strictly reduces hardware activation latency `sPdg * tClk < sFull * tClk` for clock period `tClk >= 1` (`arXiv:2612.04877`)

- **Date (UTC):** 2026-12-04T18:59:28Z
- **Original author(s):** Yibo Rui, Jiajun Zhang ([arXiv:2612.04877](https://arxiv.org/abs/2612.04877))
- **Contribution:** `contributions/2026-12-04_pdg-cordic-pos-lean` (#4804)
- **Verification:** Python `0/0/0` (`0eb295604d51a619`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CORDIC Stage-Skip Latency Bound proving skipping `sSkip >= 1` micro-rotation cycles via posit-regime decoding (`sPdg + sSkip = sFull`) strictly reduces hardware activation latency `sPdg * tClk < sFull * tClk` for clock period `tClk >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PDG-CORDIC Posit-Decode-Guided Iteration-Latency Reduction Bound) (`0/0/0`):** exact arithmetic audit (`0eb295604d51a619`).
