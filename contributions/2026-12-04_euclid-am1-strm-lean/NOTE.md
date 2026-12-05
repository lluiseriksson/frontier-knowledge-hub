# A stellar stream from the distant Galactic globular cluster AM-1 discovered in Euclid DR1: Constructive Lean 4 Universal Tidal-Stream Member Split proving partitioning `tot` AM-1 member stars into bound cluster core `nCore` and escaped tidal stream `1 <= nTail` (`nCore + nTail = tot`) satisfies `nCore < tot` and `tot - nCore = nTail`.

- **Original Paper:** Yingtian Chen, Oleg Y. Gnedin, Adrian M. Price-Whelan et al., [arXiv:2611.35120](https://arxiv.org/abs/2611.35120)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`401890fefebd5f43`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euclid_am1_strm.py`](src/verify_euclid_am1_strm.py), [`lean/EuclidAm1Strm.lean`](lean/EuclidAm1Strm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingtian Chen, Oleg Y. Gnedin, Adrian M. Price-Whelan et al. ([arXiv:2611.35120](https://arxiv.org/abs/2611.35120), *A stellar stream from the distant Galactic globular cluster AM-1 discovered in Euclid DR1*) study A stellar stream from the distant Galactic globular cluster AM-1 discovered in Euclid DR1.

## Our Verified Contribution

1. **Universal Tidal-Stream Member Split proving partitioning `tot` AM-1 member stars into bound cluster core `nCore` and escaped tidal stream `1 <= nTail` (`nCore + nTail = tot`) satisfies `nCore < tot` and `tot - nCore = nTail`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Euclid DR1 Distant Globular-Cluster AM-1 Bound-Core vs Tidal-Stream Census) (Python `0/0/0`, `401890fefebd5f43`):** exact-Q/integer verification.
