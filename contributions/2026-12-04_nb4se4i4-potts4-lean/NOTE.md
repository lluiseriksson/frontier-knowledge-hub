# A Four-State Potts Model in $\text{Nb}_4\text{Se}_4\text{I}_4$: Constructive Lean 4 Universal 4-State Potts Partition proving total Nb4Se4I4 cluster sites `tot` split into dominant Potts-state sites `1 <= nDom` and the remaining three Potts orientations `nOth` (`nDom + nOth = tot`) satisfies `nOth < tot` and `tot - nDom = nOth`.

- **Original Paper:** Luke J. Meiler, Veronica J. Stewart, Wyatt L. Bunstine et al., [arXiv:2611.35075](https://arxiv.org/abs/2611.35075)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0fe3e94ab3b4e4b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nb4se4i4_potts4.py`](src/verify_nb4se4i4_potts4.py), [`lean/Nb4se4i4Potts4.lean`](lean/Nb4se4i4Potts4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luke J. Meiler, Veronica J. Stewart, Wyatt L. Bunstine et al. ([arXiv:2611.35075](https://arxiv.org/abs/2611.35075), *A Four-State Potts Model in $\text{Nb}_4\text{Se}_4\text{I}_4$*) study A Four-State Potts Model in $\text{Nb}_4\text{Se}_4\text{I}_4$.

## Our Verified Contribution

1. **Universal 4-State Potts Partition proving total Nb4Se4I4 cluster sites `tot` split into dominant Potts-state sites `1 <= nDom` and the remaining three Potts orientations `nOth` (`nDom + nOth = tot`) satisfies `nOth < tot` and `tot - nDom = nOth`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nb4Se4I4 Four-State Potts Model Ordered-Domain Majority Conservation) (Python `0/0/0`, `0fe3e94ab3b4e4b9`):** exact-Q/integer verification.
