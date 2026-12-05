# Sweep #10348 — Coalgebraic Rigidity of Derived Exponential Functors and Functoriality of Dold-Puppe-Thom for n>=2 (`arXiv:2607.07536`, Cycle #796)

- **Date:** 2026-12-05
- **Paper:** *On Equivalences of Derived Exponential Functors*, `arXiv:2607.07536` (`Homotopical Algebra, Exponential Functors & Eilenberg-MacLane Homology`)
- **Contribution:** [#9886 — `contributions/2026-12-05_zakharov_derived_exponential_functors/NOTE.md`](../contributions/2026-12-05_zakharov_derived_exponential_functors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10378` | **Lemma ID:** `LEM-2026-12-05-333316155`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zakharov_derived_exponential_functors.py`, `-W error`, 68 exact Pirashvili-SP/hockey-stick/DPT-threshold checks, sha256 `9aca64773e24ac7e134f964883a45d7a6ea11c614fcad97086f202c7e43ea778`) + Lean 4.36.0 (`ZakharovDerivedExpFunctors.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9aca64773e24ac7e134f964883a45d7a6ea11c614fcad97086f202c7e43ea778`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Coalgebraic determination of derived Hopf algebras: for P in D^{>=3}_perf(Ab), multiplication in F(Z) is forgotten—only its augmented coalgebra structure determines L^* F(P).
- Resolution of Dold-Puppe-Thom functoriality: settles that functoriality of H_*(K(A,n);Z) = L_* Sym(A[n]) holds universally for n >= 2 despite failing at n=1.
- Derived binomial vs divided powers: connects H^*(K(A,n); Z) to a derived isomorphism L^* Bin ~= L^* Gamma.
