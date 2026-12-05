# Asymptotic inapproximability bounds for MMS allocations: Constructive Lean 4 Universal 3-Agent MMS Proportional Ceiling proving any 3-bundle partition `v1 + v2 + v3 = V` bounds the maximin bundle by the proportional share `3 * min v1 (min v2 v3) <= V` and `min v1 (min v2 v3) <= V / 3`

- **Original Paper:** Uriel Feige, Vadim Grinberg, [arXiv:2612.06238](https://arxiv.org/abs/2612.06238)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4eddd71ab9215758`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mms_inapprox_gt.py`](src/verify_mms_inapprox_gt.py), [`lean/MmsInapproxGt.lean`](lean/MmsInapproxGt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Uriel Feige, Vadim Grinberg ([arXiv:2612.06238](https://arxiv.org/abs/2612.06238), *Asymptotic inapproximability bounds for MMS allocations*) study Asymptotic inapproximability bounds for MMS allocations.

## Our Verified Contribution

1. **Universal 3-Agent MMS Proportional Ceiling proving any 3-bundle partition `v1 + v2 + v3 = V` bounds the maximin bundle by the proportional share `3 * min v1 (min v2 v3) <= V` and `min v1 (min v2 v3) <= V / 3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Maximin-Share (MMS) Fair-Division Proportional Pigeonhole Bound) (Python `0/0/0`, `4eddd71ab9215758`):** exact-Q/integer verification.
