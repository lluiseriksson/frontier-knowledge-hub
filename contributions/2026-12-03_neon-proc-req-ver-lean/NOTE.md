# NEON: Procedural Error Detection as Requirement Verification against Normal Executions: Constructive Lean 4 Universal procedural-verification equivalence proving that for `s <= R` satisfied task requirements, an execution is normal/error-free (`R - s = 0`) IFF every requirement derived from normal executions holds (`s = R`)

- **Original Paper:** Sebeen Jeong, Jiu Won, Chaewon Park, Kibeom Hong, [arXiv:2612.03894](https://arxiv.org/abs/2612.03894)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`126e3f699e0611fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neon_proc_req_ver.py`](src/verify_neon_proc_req_ver.py), [`lean/NeonProcReqVer.lean`](lean/NeonProcReqVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebeen Jeong, Jiu Won, Chaewon Park, Kibeom Hong ([arXiv:2612.03894](https://arxiv.org/abs/2612.03894), *NEON: Procedural Error Detection as Requirement Verification against Normal Executions*) study NEON: Procedural Error Detection as Requirement Verification against Normal Executions.

## Our Verified Contribution

1. **Universal procedural-verification equivalence proving that for `s <= R` satisfied task requirements, an execution is normal/error-free (`R - s = 0`) IFF every requirement derived from normal executions holds (`s = R`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NEON Procedural Requirement-Verification Zero-Violation Equivalence) (Python `0/0/0`, `126e3f699e0611fe`):** exact-Q/integer verification.
