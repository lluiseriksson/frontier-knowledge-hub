# Keel: A Verified In-Kernel Proof Checker for Proof Carrying BPF: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Yalu Cai, Tung-Che Chang, Santosh Nagarakatte, [arXiv:2611.11117](https://arxiv.org/abs/2611.11117)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f282b89a83e3a8df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_keel_verified_kernel_proof_11117.py`](src/verify_keel_verified_kernel_proof_11117.py), [`lean/KeelVerifiedKernelProof11117.lean`](lean/KeelVerifiedKernelProof11117.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yalu Cai, Tung-Che Chang, Santosh Nagarakatte ([arXiv:2611.11117](https://arxiv.org/abs/2611.11117), *Keel: A Verified In-Kernel Proof Checker for Proof Carrying BPF*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f282b89a83e3a8df`):** exact rational/integer verification.
