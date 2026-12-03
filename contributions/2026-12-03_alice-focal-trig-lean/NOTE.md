# Online Trigger Studies for ALICE FoCal: Constructive Lean 4 Universal online-trigger DAQ-rate reduction theorem (`R_out = R_in / K`, `R_in > 0`, `0 < K1 < K2`)

- **Original Paper:** Mauro R. Cosentino for the ALICE Collaboration, [arXiv:2612.00038](https://arxiv.org/abs/2612.00038)
- **Date (UTC):** 2026-12-03T22:41:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00ae0cf094f096cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alice_focal_trig.py`](src/verify_alice_focal_trig.py), [`lean/AliceFocalTrig.lean`](lean/AliceFocalTrig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mauro R. Cosentino for the ALICE Collaboration ([arXiv:2612.00038](https://arxiv.org/abs/2612.00038), *Online Trigger Studies for ALICE FoCal*) study Online Trigger Studies for ALICE FoCal.

## Our Verified Contribution

1. **Universal online-trigger DAQ-rate reduction theorem (`R_out = R_in / K`, `R_in > 0`, `0 < K1 < K2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`ALICE FoCal` Online Trigger Studies: DAQ Rate-Rejection Scaling Law) (Python `0/0/0`, `00ae0cf094f096cc`):** exact-Q/integer verification.
