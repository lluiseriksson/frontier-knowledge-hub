# Mean Hausdorff Dimension of Full Shifts: Constructive Lean 4 Universal Cylinder-Covering Scaling Law, Product Mean-Dimension Additivity & Zero-Axiom [] Sharp Cantor Bracket 17/27 < log_3(2) < 12/19

- **Original Paper:** Chunlin Liu, Gustavo Pessil, Ruxi Shi, Adam Spiewak, [arXiv:2612.04016](https://arxiv.org/abs/2612.04016)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22b84429ac7b2b98`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mean_hausdorff_full_shifts.py`](src/verify_mean_hausdorff_full_shifts.py), [`lean/MeanHausdorffFullShifts.lean`](lean/MeanHausdorffFullShifts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunlin Liu, Gustavo Pessil, Ruxi Shi, and Adam Spiewak ([arXiv:2612.04016](https://arxiv.org/abs/2612.04016), *Mean Hausdorff dimension of full shifts*) determine exact values and structural properties of the mean Hausdorff dimension of full shifts over metric spaces.

## Our Verified Contribution

1. **Universal Full-Shift Cylinder-Covering Scaling `(m^d)^n = m^{dn}`, Universal Product Mean-Dimension Additivity `m^{d1 n} m^{d2 n} = m^{(d1+d2)n}` & Zero-Axiom `[]` Sharp Cantor Hausdorff Bracket `17/27 < log_3(2) < 12/19` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact full-shift box-covering scaling and product additivity, plus certifies `3^{17} < 2^{27}` and `2^{19} < 3^{12}` with zero axioms.
2. **Full-Shift Covering (`d=1..5`), Middle-Third Cantor Lebesgue Contraction & Sharp Rational Hausdorff Bracket Audit (Python `0/0/0`):** verifies exact scaling and product additivity.
