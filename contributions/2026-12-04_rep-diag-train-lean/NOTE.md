# Can Representation Diagnostics Guide Further Training?: Constructive Lean 4 Universal Diagnostic-Guided Compute Savings proving halting saturated training `eSave >= 1` epochs early (`eStop + eSave = eFull`) strictly lowers training compute `eStop * cEp < eFull * cEp` for per-epoch cost `cEp >= 1`

- **Original Paper:** Ji Dai, Jiayi Li, Zihan Zhou, Quan Fang, [arXiv:2612.05179](https://arxiv.org/abs/2612.05179)
- **Date (UTC):** 2026-12-04T19:00:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4c4a46d970171f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rep_diag_train.py`](src/verify_rep_diag_train.py), [`lean/RepDiagTrain.lean`](lean/RepDiagTrain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ji Dai, Jiayi Li, Zihan Zhou, Quan Fang ([arXiv:2612.05179](https://arxiv.org/abs/2612.05179), *Can Representation Diagnostics Guide Further Training?*) study Can Representation Diagnostics Guide Further Training?.

## Our Verified Contribution

1. **Universal Diagnostic-Guided Compute Savings proving halting saturated training `eSave >= 1` epochs early (`eStop + eSave = eFull`) strictly lowers training compute `eStop * cEp < eFull * cEp` for per-epoch cost `cEp >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Representation-Diagnostics Guided Training Early-Termination Compute Bound) (Python `0/0/0`, `d4c4a46d970171f6`):** exact-Q/integer verification.
