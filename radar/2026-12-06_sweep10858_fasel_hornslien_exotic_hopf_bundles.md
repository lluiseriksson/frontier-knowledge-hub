# Sweep #10858 — Explicit Integral Polynomial Suspended Hopf Maps Q_4 -> Q_3 Over Z & Rank-2 Bundle on Jouanolou Device J^3_k (`arXiv:2604.12541`, Cycle #861)

- **Date:** 2026-12-06
- **Paper:** *Exotic Hopf maps, weight shifting and applications to vector bundles*, `arXiv:2604.12541` (`Motivic Homotopy Theory, Split Quadrics, Exotic Hopf Maps & Algebraic Vector Bundles`)
- **Contribution:** [#10309 — `contributions/2026-12-06_fasel_hornslien_exotic_hopf_bundles/NOTE.md`](../contributions/2026-12-06_fasel_hornslien_exotic_hopf_bundles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10888` | **Lemma ID:** `LEM-2026-12-06-333316220`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_fasel_hornslien_exotic_hopf_bundles.py`, `-W error`, 4906 exact quadric Q_4 / SL_2(Z) / mod-2 polynomial checks, sha256 `50f75f745eadbf0e02dea5f872957511eff5003348eea9dd03c930aa64730a85`) + Lean 4.36.0 (`FaselHornslienExoticHopfBundles.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `50f75f745eadbf0e02dea5f872957511eff5003348eea9dd03c930aa64730a85`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit exotic Hopf matrices (Main Theorems 1 & 2): constructs integral polynomial SL_2(Z[Q_4]) representatives of Sigma eta over Z.
- Weight-shifting & P^1-suspension: gives systematic polynomial suspension construction Q_i -> Q_j lifting to Q_{i+2} -> Q_{j+2}.
- Jouanolou rank-2 bundle: exhibits an explicit 3x3 rank-2 idempotent on J^3_k with trivial Chern classes and nontrivial Atiyah-Rees invariant over C.
