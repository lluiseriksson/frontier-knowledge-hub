# Sweep #11424 — Geometric Presentations of Improved Milnor K-Groups of Artin Algebras and Bass-Tate-Kato Norms (`arXiv:2511.22489`, Cycle #982)

- **Date:** 2026-12-06
- **Paper:** *Geometric presentations of Milnor K-groups of certain Artin algebras and Bass-Tate-Kato norms*, `arXiv:2511.22489` (`Motivic Cohomology, Algebraic Cycles & Milnor K-Theory`)
- **Contribution:** [#10762 — `contributions/2026-12-06_park_geometric_milnor_k_artin_norms/NOTE.md`](../contributions/2026-12-06_park_geometric_milnor_k_artin_norms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11454` | **Lemma ID:** `LEM-2026-12-06-333316341`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_park_geometric_milnor_k_artin_norms.py`, `-W error`, 55 checks) + Lean 4.36.0 (`ParkGeometricMilnorKArtinNorms.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6274aa0bc6d92738399586a8575e23f4e40f37126c364335d69263628dce923d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Geometric Presentation Over 1D Henselian Schemes (Theorem 1.1.1): proves K^hat_n^M(k_{m+1}) ~ CH^n_d(X/(m+1), n) and K^hat_n^M(k_{m+1}, (t^r)) ~ CH^n_{v,>=r}(X/(m+1), n) via inductive lexicographic moving.
- Characteristic-Free Bass-Tate-Kato Norms (Theorem 1.1.2): transfers finite cycle push-forwards to transitive norms/traces on improved Milnor K-theory without separability hypotheses.
