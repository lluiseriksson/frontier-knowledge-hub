# uniAtlas: Training-Free Universal Multimodal Atlas Building: Constructive Lean 4 Universal atlas-building speedup proving registering `4 <= N` multimodal scans to a single universal template (`2 * N` doubled ops) strictly beats all-pairs quadratic registration (`2 * N < N * (N - 1)`)

- **Original Paper:** Basar Demir, Wei Teng Kwan, Soumitri Chattopadhyay, Thomas Hastings Greer, Yinzhu Jin, Lin Tian, [arXiv:2612.01417](https://arxiv.org/abs/2612.01417)
- **Date (UTC):** 2026-12-04T09:45:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06334e6f9723b839`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uniatlas_mm_reg.py`](src/verify_uniatlas_mm_reg.py), [`lean/UniatlasMmReg.lean`](lean/UniatlasMmReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Basar Demir, Wei Teng Kwan, Soumitri Chattopadhyay, Thomas Hastings Greer, Yinzhu Jin, Lin Tian ([arXiv:2612.01417](https://arxiv.org/abs/2612.01417), *uniAtlas: Training-Free Universal Multimodal Atlas Building*) study uniAtlas: Training-Free Universal Multimodal Atlas Building.

## Our Verified Contribution

1. **Universal atlas-building speedup proving registering `4 <= N` multimodal scans to a single universal template (`2 * N` doubled ops) strictly beats all-pairs quadratic registration (`2 * N < N * (N - 1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (uniAtlas Template-Star Registration Complexity Dominance) (Python `0/0/0`, `06334e6f9723b839`):** exact-Q/integer verification.
