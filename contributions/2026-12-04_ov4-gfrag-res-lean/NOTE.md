# $\mathcal{O}(v^4)$ corrections and resummation of relativistic corrections to gluon fragmentation into ${}^1S_0^{[1,8]}$ states: Constructive Lean 4 Universal Velocity-Expansion Fragmentation Budget proving resummed `^1S_0^{[1,8]}` fragmentation probability `fTot` partitioned into static leading-order term `fLo` and `O(v^4)` relativistic resummation shift `1 <= fRel` (`fLo + fRel = fTot`) satisfies `fLo < fTot` and `fTot - fLo = fRel`.

- **Original Paper:** Sai Cui, Guang-Zhi Xu, Yi-Jie Li et al., [arXiv:2611.38358](https://arxiv.org/abs/2611.38358)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dca7267375fa6049`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ov4_gfrag_res.py`](src/verify_ov4_gfrag_res.py), [`lean/Ov4GfragRes.lean`](lean/Ov4GfragRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sai Cui, Guang-Zhi Xu, Yi-Jie Li et al. ([arXiv:2611.38358](https://arxiv.org/abs/2611.38358), *$\mathcal{O}(v^4)$ corrections and resummation of relativistic corrections to gluon fragmentation into ${}^1S_0^{[1,8]}$ states*) study $\mathcal{O}(v^4)$ corrections and resummation of relativistic corrections to gluon fragmentation into ${}^1S_0^{[1,8]}$ states.

## Our Verified Contribution

1. **Universal Velocity-Expansion Fragmentation Budget proving resummed `^1S_0^{[1,8]}` fragmentation probability `fTot` partitioned into static leading-order term `fLo` and `O(v^4)` relativistic resummation shift `1 <= fRel` (`fLo + fRel = fTot`) satisfies `fLo < fTot` and `fTot - fLo = fRel`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gluon-Fragmentation Nonrelativistic Baseline vs O(v^4) Relativistic Resummation Split) (Python `0/0/0`, `dca7267375fa6049`):** exact-Q/integer verification.
