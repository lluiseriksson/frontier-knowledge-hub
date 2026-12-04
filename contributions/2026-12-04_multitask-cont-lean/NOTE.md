# Multitask Contracts: Realizing the Value of Bundling: Constructive Lean 4 Universal Bundling-Synergy Conservation proving whenever a bundled multitask contract beats separate contracts (`v1 + v2 < vBun`), positive bundling surplus `1 <= vBun - (v1 + v2)` satisfies exact decomposition `(v1 + v2) + (vBun - (v1 + v2)) = vBun`

- **Original Paper:** Eden Saig, Inbal Talgam-Cohen, Yael Tolkowsky, [arXiv:2612.06008](https://arxiv.org/abs/2612.06008)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5ed0a371f0281a63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multitask_cont.py`](src/verify_multitask_cont.py), [`lean/MultitaskCont.lean`](lean/MultitaskCont.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eden Saig, Inbal Talgam-Cohen, Yael Tolkowsky ([arXiv:2612.06008](https://arxiv.org/abs/2612.06008), *Multitask Contracts: Realizing the Value of Bundling*) study Multitask Contracts: Realizing the Value of Bundling.

## Our Verified Contribution

1. **Universal Bundling-Synergy Conservation proving whenever a bundled multitask contract beats separate contracts (`v1 + v2 < vBun`), positive bundling surplus `1 <= vBun - (v1 + v2)` satisfies exact decomposition `(v1 + v2) + (vBun - (v1 + v2)) = vBun` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multitask Contract Bundling Super-Additive Surplus Conservation) (Python `0/0/0`, `5ed0a371f0281a63`):** exact-Q/integer verification.
