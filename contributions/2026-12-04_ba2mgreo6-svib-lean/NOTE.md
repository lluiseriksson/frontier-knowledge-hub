# Spin-vibronic order in Ba$_2$MgReO$_6$: Constructive Lean 4 Universal Spin-Vibronic Energy Partition proving total multipolar stabilization energy `eTot` decomposed into dynamic Jahn-Teller vibronic coupling `eJt` and superexchange magnetic coupling `1 <= eEx` (`eJt + eEx = eTot`) satisfies `eJt < eTot` and `eTot - eJt = eEx`.

- **Original Paper:** Zhishuo Huang, Takumi Gengo, Teruki Matsuzaki et al., [arXiv:2611.33814](https://arxiv.org/abs/2611.33814)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c25d70674e78c159`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ba2mgreo6_svib.py`](src/verify_ba2mgreo6_svib.py), [`lean/Ba2mgreo6Svib.lean`](lean/Ba2mgreo6Svib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhishuo Huang, Takumi Gengo, Teruki Matsuzaki et al. ([arXiv:2611.33814](https://arxiv.org/abs/2611.33814), *Spin-vibronic order in Ba$_2$MgReO$_6$*) study Spin-vibronic order in Ba$_2$MgReO$_6$.

## Our Verified Contribution

1. **Universal Spin-Vibronic Energy Partition proving total multipolar stabilization energy `eTot` decomposed into dynamic Jahn-Teller vibronic coupling `eJt` and superexchange magnetic coupling `1 <= eEx` (`eJt + eEx = eTot`) satisfies `eJt < eTot` and `eTot - eJt = eEx`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Double-Perovskite Ba2MgReO6 Jahn-Teller-Vibronic vs Spin-Exchange Energy Split) (Python `0/0/0`, `c25d70674e78c159`):** exact-Q/integer verification.
