# PQCImplement-Bench: Evaluating LLMs on Implementing NIST Post-Quantum Standards in Production Cryptographic Libraries: Constructive Lean 4 Universal Cooley-Tukey NTT Butterfly Exact Inverse & Zero-Axiom FIPS 203/204 Modulus/Montgomery Kernel

- **Original Paper:** Souhardya Saha Dip, Moshood A. Fakorede, A. B. Siddique, Umar Farooq, [arXiv:2612.03088](https://arxiv.org/abs/2612.03088)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`01610c2ba092a00f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pqc_fips_ntt.py`](src/verify_pqc_fips_ntt.py), [`lean/PqcFipsNtt.lean`](lean/PqcFipsNtt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Souhardya Saha Dip, Moshood A. Fakorede, A. B. Siddique, Umar Farooq ([arXiv:2612.03088](https://arxiv.org/abs/2612.03088), *PQCImplement-Bench: Evaluating LLMs on Implementing NIST Post-Quantum Standards in Production Cryptographic Libraries*) benchmark LLM implementations of NIST post-quantum standards ML-KEM, ML-DSA, and SLH-DSA (FIPS 203-205) in production libraries.

## Our Verified Contribution

1. **Universal Cooley-Tukey NTT Butterfly Exact Inverse & Zero-Axiom FIPS 203/204 Modulus/Montgomery Kernel (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer ML-KEM 3329 & ML-DSA 8380417 NTT Root Audit (Python `0/0/0`, `01610c2ba092a00f`):** exact-Q/integer verification.
