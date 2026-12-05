# Sweep #10381 — Odd Koschorke Classes k_p^odd = c_{1/2}...c_{(2p-1)/2} via Quasi-Manifolds (`arXiv:2605.24205`, Cycle #829)

- **Date:** 2026-12-05
- **Paper:** *Odd Koschorke Classes*, `arXiv:2605.24205` (`Self-Adjoint Fredholm K^1-Theory, Odd Koschorke Classes & Virasoro Bases`)
- **Contribution:** [#9919 — `contributions/2026-12-05_horie_odd_koschorke_classes/NOTE.md`](../contributions/2026-12-05_horie_odd_koschorke_classes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10411` | **Lemma ID:** `LEM-2026-12-05-333316188`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_horie_odd_koschorke_classes.py`, `-W error`, 130 exact Hermitian-codim/Hankel-permutation/Chern-degree checks, sha256 `7e5d1a190d8faa4cb557bbe37976dd74eb47e57c1182aa8604a6d3514956b398`) + Lean 4.36.0 (`HorieOddKoschorkeClasses.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7e5d1a190d8faa4cb557bbe37976dd74eb47e57c1182aa8604a6d3514956b398`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Odd Chern product formula (Theorem thm:intro-universal-odd-koschorke): proves k_p^odd = prod_{m=0}^{p-1} c_{(2m+1)/2} in H^{p^2}(Fred_sa^1) via Cibotaru quasi-manifolds.
- Homotopy kernel reduction: chi_p^odd(A) = 0 on a CW complex X guarantees A|_{X^{(p^2)}} deforms to dim_C ker B_x < p everywhere.
- Twisted odd K & super-Virasoro expansion: realizes real odd twisted K classes and expresses super-Virasoro singular vectors in generalized odd Koschorke bases.
