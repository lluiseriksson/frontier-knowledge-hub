# A Thermodynamically Consistent Model of a Rechargeable Salt-in-Polyelectrolyte Battery: Constructive Lean 4 Universal Transference-Number Balance proving total ionic current fraction `tTot` partitioned into mobile cation transference `tCat` and residual counter-ion motion `1 <= tAni` (`tCat + tAni = tTot`) satisfies `tCat < tTot` and `tTot - tCat = tAni`.

- **Original Paper:** Charlotte Beckford, Rajeev Kumar, Steven M. Wise, [arXiv:2611.34415](https://arxiv.org/abs/2611.34415)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c24c66f861f724f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polyelec_batt.py`](src/verify_polyelec_batt.py), [`lean/PolyelecBatt.lean`](lean/PolyelecBatt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charlotte Beckford, Rajeev Kumar, Steven M. Wise ([arXiv:2611.34415](https://arxiv.org/abs/2611.34415), *A Thermodynamically Consistent Model of a Rechargeable Salt-in-Polyelectrolyte Battery*) study A Thermodynamically Consistent Model of a Rechargeable Salt-in-Polyelectrolyte Battery.

## Our Verified Contribution

1. **Universal Transference-Number Balance proving total ionic current fraction `tTot` partitioned into mobile cation transference `tCat` and residual counter-ion motion `1 <= tAni` (`tCat + tAni = tTot`) satisfies `tCat < tTot` and `tTot - tCat = tAni`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Salt-in-Polyelectrolyte Battery Cation-vs-Anion Transference-Number Conservation) (Python `0/0/0`, `c24c66f861f724f2`):** exact-Q/integer verification.
