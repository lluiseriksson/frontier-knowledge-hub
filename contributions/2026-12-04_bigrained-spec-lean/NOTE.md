# Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets: Constructive Lean 4 Universal Bi-Grained Subnet Compute Bound proving combined coarse+fine draft subnet cost `cCoarse + cFine < cFull` over `k >= 1` draft positions strictly beats full-model autoregressive drafting `k * (cCoarse + cFine) < k * cFull`

- **Original Paper:** Xinxin Zhang, Pu Zhao, Cheng Ji, Chao Wu, [arXiv:2612.05672](https://arxiv.org/abs/2612.05672)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7650eef69a318281`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bigrained_spec.py`](src/verify_bigrained_spec.py), [`lean/BigrainedSpec.lean`](lean/BigrainedSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinxin Zhang, Pu Zhao, Cheng Ji, Chao Wu ([arXiv:2612.05672](https://arxiv.org/abs/2612.05672), *Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets*) study Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets.

## Our Verified Contribution

1. **Universal Bi-Grained Subnet Compute Bound proving combined coarse+fine draft subnet cost `cCoarse + cFine < cFull` over `k >= 1` draft positions strictly beats full-model autoregressive drafting `k * (cCoarse + cFine) < k * cFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bi-Grained Self-Speculative Draft-Subnet Compute Savings) (Python `0/0/0`, `7650eef69a318281`):** exact-Q/integer verification.
