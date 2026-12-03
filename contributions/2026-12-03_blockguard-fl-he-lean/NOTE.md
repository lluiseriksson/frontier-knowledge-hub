# BlockGuard: Serverless Selective Homomorphic Encryption for Federated Learning: Constructive Lean 4 Universal Selective-HE Ciphertext Budget Reduction & Additive Homomorphism Aggregation Law

- **Original Paper:** Amine Barrak, [arXiv:2612.00377](https://arxiv.org/abs/2612.00377)
- **Date (UTC):** 2026-12-03T17:03:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07e754a55cb8e14d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blockguard_fl_he.py`](src/verify_blockguard_fl_he.py), [`lean/BlockguardFlHe.lean`](lean/BlockguardFlHe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amine Barrak ([arXiv:2612.00377](https://arxiv.org/abs/2612.00377), *BlockGuard: Serverless Selective Homomorphic Encryption for Federated Learning*) apply selective homomorphic encryption to sensitive gradient blocks in serverless federated learning, preserving additive aggregation while cutting HE overhead.

## Our Verified Contribution

1. **Universal Selective-HE Ciphertext Budget Reduction & Additive Homomorphism Aggregation Law (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Selective Block HE Overhead & Additive Aggregation Audit (Python `0/0/0`, `07e754a55cb8e14d`):** exact-Q/integer verification.
