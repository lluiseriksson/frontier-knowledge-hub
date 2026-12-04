# PDG-CORDIC: A Posit-Decode-Guided Low-Latency CORDIC for Activation Function: Constructive Lean 4 Universal CORDIC Stage-Skip Latency Bound proving skipping `sSkip >= 1` micro-rotation cycles via posit-regime decoding (`sPdg + sSkip = sFull`) strictly reduces hardware activation latency `sPdg * tClk < sFull * tClk` for clock period `tClk >= 1`

- **Original Paper:** Yibo Rui, Jiajun Zhang, [arXiv:2612.04877](https://arxiv.org/abs/2612.04877)
- **Date (UTC):** 2026-12-04T18:59:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0eb295604d51a619`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pdg_cordic_pos.py`](src/verify_pdg_cordic_pos.py), [`lean/PdgCordicPos.lean`](lean/PdgCordicPos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yibo Rui, Jiajun Zhang ([arXiv:2612.04877](https://arxiv.org/abs/2612.04877), *PDG-CORDIC: A Posit-Decode-Guided Low-Latency CORDIC for Activation Function*) study PDG-CORDIC: A Posit-Decode-Guided Low-Latency CORDIC for Activation Function.

## Our Verified Contribution

1. **Universal CORDIC Stage-Skip Latency Bound proving skipping `sSkip >= 1` micro-rotation cycles via posit-regime decoding (`sPdg + sSkip = sFull`) strictly reduces hardware activation latency `sPdg * tClk < sFull * tClk` for clock period `tClk >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PDG-CORDIC Posit-Decode-Guided Iteration-Latency Reduction Bound) (Python `0/0/0`, `0eb295604d51a619`):** exact-Q/integer verification.
