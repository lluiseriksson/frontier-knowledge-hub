# PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?: Constructive Lean 4 Universal PQC-Migration Completeness Equivalence proving for `pqc + leg = tot` cryptographic call sites, full post-quantum compliance (`pqc = tot`) holds if and only if quantum-vulnerable legacy sites vanish (`leg = 0`)

- **Original Paper:** Krishna Upadhyay, Daniel Liu, A.B. Siddique, Umar Farooq, [arXiv:2612.06106](https://arxiv.org/abs/2612.06106)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a83042112a346b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pqcmigrate_bch.py`](src/verify_pqcmigrate_bch.py), [`lean/PqcmigrateBch.lean`](lean/PqcmigrateBch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Krishna Upadhyay, Daniel Liu, A.B. Siddique, Umar Farooq ([arXiv:2612.06106](https://arxiv.org/abs/2612.06106), *PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?*) study PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?.

## Our Verified Contribution

1. **Universal PQC-Migration Completeness Equivalence proving for `pqc + leg = tot` cryptographic call sites, full post-quantum compliance (`pqc = tot`) holds if and only if quantum-vulnerable legacy sites vanish (`leg = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PQCMigrate-Bench Post-Quantum Cryptographic Migration Compliance Equivalence) (Python `0/0/0`, `5a83042112a346b2`):** exact-Q/integer verification.
