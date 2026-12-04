# When Diagnostics Mislead in Verified Code Repair: Constructive Lean 4 Universal code-repair diagnosis criterion proving under `nRoot + nSymp = N`, misleading symptom-only patches vanish (`nSymp = 0`) IFF all `N` verified repairs fix the underlying root cause (`nRoot = N`)

- **Original Paper:** Junyi Yang, [arXiv:2612.02545](https://arxiv.org/abs/2612.02545)
- **Date (UTC):** 2026-12-04T04:51:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdd170c22042607c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mislead_diag_80.py`](src/verify_mislead_diag_80.py), [`lean/MisleadDiag80.lean`](lean/MisleadDiag80.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyi Yang ([arXiv:2612.02545](https://arxiv.org/abs/2612.02545), *When Diagnostics Mislead in Verified Code Repair*) study When Diagnostics Mislead in Verified Code Repair.

## Our Verified Contribution

1. **Universal code-repair diagnosis criterion proving under `nRoot + nSymp = N`, misleading symptom-only patches vanish (`nSymp = 0`) IFF all `N` verified repairs fix the underlying root cause (`nRoot = N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Verified Code-Repair Misleading-Diagnosis Root-vs-Symptom Conservation) (Python `0/0/0`, `fdd170c22042607c`):** exact-Q/integer verification.
