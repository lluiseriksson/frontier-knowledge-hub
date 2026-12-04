# FrankenAMT: A deformed transformer-classifier for symbolic beat tracking: Constructive Lean 4 Universal metric-grid recurrence proving appending one musical bar of meter `M` to `B` tracked bars advances symbolic beat index by exact `M` (`(B + 1) * M = B * M + M`)

- **Original Paper:** Marin Jezidžić, Matej Mihelčić, [arXiv:2612.04163](https://arxiv.org/abs/2612.04163)
- **Date (UTC):** 2026-12-04T07:16:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`44534f206c8929e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frankenamt_beat.py`](src/verify_frankenamt_beat.py), [`lean/FrankenamtBeat.lean`](lean/FrankenamtBeat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marin Jezidžić, Matej Mihelčić ([arXiv:2612.04163](https://arxiv.org/abs/2612.04163), *FrankenAMT: A deformed transformer-classifier for symbolic beat tracking*) study FrankenAMT: A deformed transformer-classifier for symbolic beat tracking.

## Our Verified Contribution

1. **Universal metric-grid recurrence proving appending one musical bar of meter `M` to `B` tracked bars advances symbolic beat index by exact `M` (`(B + 1) * M = B * M + M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FrankenAMT Symbolic Bar-Beat Downbeat-Period Conservation) (Python `0/0/0`, `44534f206c8929e7`):** exact-Q/integer verification.
