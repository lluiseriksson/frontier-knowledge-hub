# Sweep #10842 — Rational Model r -> tr_k(mu_2^R(r,-)) for Becker-Gottlieb Transfer & Vanishing of 1-Loop Graph Classes (`arXiv:2604.24709`, Cycle #845)

- **Date:** 2026-12-06
- **Paper:** *A rational model for the fiberwise THH transfer II: A_infinity-algebras*, `arXiv:2604.24709` (`Fiberwise THH Transfer, A_infinity-Algebras, Becker-Gottlieb Transfer & Lie Graph Complexes`)
- **Contribution:** [#10293 — `contributions/2026-12-06_naef_stoll_fiberwise_thh_ainf/NOTE.md`](../contributions/2026-12-06_naef_stoll_fiberwise_thh_ainf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10872` | **Lemma ID:** `LEM-2026-12-06-333316204`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_naef_stoll_fiberwise_thh_ainf.py`, `-W error`, 4843 exact Fraction/Stasheff/Koszul/graph-Euler checks, sha256 `0809f543d99afc1e7872c69be9788581c6925b1cd988c82d06d157faae655b9c`) + Lean 4.36.0 (`NaefStollFiberwiseThhAinf.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0809f543d99afc1e7872c69be9788581c6925b1cd988c82d06d157faae655b9c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- A_infty Becker-Gottlieb transfer (Corollary intro:cor:BG): modeled rationally by r -> tr_k(mu_2^R(r,-)).
- One-loop graph class vanishing (Theorem intro:thm:graph_classes, intro:thm:trace_vanishes): kappa_wheel kills all positive-degree classes in GC_1^wheel on compact simply connected manifold bundles.
- Rational THH-simple model: constructs rational model for fiberwise THH-simple structures in the concordance stable range.
