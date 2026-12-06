# Sweep #10859 — Comparison of Parametric T(n)-Equivalences, v_n-Periodic Homotopy & L_n^f Omega^infty E Pullback (`arXiv:2604.10867`, Cycle #862)

- **Date:** 2026-12-06
- **Paper:** *On periodic homotopy and homology equivalences of spaces*, `arXiv:2604.10867` (`Chromatic Homotopy Theory, Telescope Localizations T(n) & Infinite Loop Spaces`)
- **Contribution:** [#10310 — `contributions/2026-12-06_barkan_heuts_shi_periodic_tn_eq/NOTE.md`](../contributions/2026-12-06_barkan_heuts_shi_periodic_tn_eq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10889` | **Lemma ID:** `LEM-2026-12-06-333316221`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_barkan_heuts_shi_periodic_tn_eq.py`, `-W error`, 232 exact chromatic-|v_n|/connectivity-cutoff/pullback checks, sha256 `0c01fd379f83f58b16ffc764e58802cd458d271aaf254b7aded8b3ea2d14ea0d`) + Lean 4.36.0 (`BarkanHeutsShiPeriodicTnEq.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0c01fd379f83f58b16ffc764e58802cd458d271aaf254b7aded8b3ea2d14ea0d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Parametric T(n)-equivalence criterion (Theorems thm:mainabs, thm:mainhomologytohtpy, thm:mainhtpytohomology): sharp comparison between T(n)-local local systems and v_n-periodic homotopy.
- Infinite loop space characterization (Theorem thm:maininfloop): L_{n-1}^f = 0 makes T(n) vs parametric T(n)-equivalence equivalent to tau_{<=n} vs tau_{<=n+1} plus v_n-equivalence.
- Telescopic Kuhn & pullback decomposition (Corollaries cor:KuhnT(n), cor:T(n)localinfiniteloop): tau_{>m} Omega^infty E -> tau_{>n} Omega^infty E is a T(n)-equivalence for m > n.
