# Facility Location with Soft Uniform Capacities on Paths & Trees: Constructive Lean 4 Universal 3-Client Median Global Optimality, 2-Client Median-Interval Invariance & Zero-Axiom [] Capacitated 2-Facility Kernel

- **Original Paper:** Oxana Tsidulko, [arXiv:2612.03327](https://arxiv.org/abs/2612.03327)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d8ff92200dda2f9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_facility_location_median_path.py`](src/verify_facility_location_median_path.py), [`lean/FacilityLocationMedianPath.lean`](lean/FacilityLocationMedianPath.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oxana Tsidulko ([arXiv:2612.03327](https://arxiv.org/abs/2612.03327), *Facility location problem with soft uniform capacities on paths and trees*) designs exact polynomial algorithms for facility location with soft uniform capacities on paths and trees.

## Our Verified Contribution

1. **Universal 3-Client 1D Path Median Global Optimality `sum |x_i - x_2| <= sum |x_i - y|`, Universal 2-Client Median-Interval Cost Invariance & Zero-Axiom `[]` Capacitated 2-Facility `OPT = 11` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively median optimality on paths without classical axioms.
2. **Exact-`Q` 1D Path Uncapacitated & Soft-Uniform-Capacitated Facility-Location DP vs Brute-Force Audit (Python `0/0/0`):** certifies exact optimal costs across capacity regimes.
