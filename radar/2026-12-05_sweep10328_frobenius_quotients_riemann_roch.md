# Sweep #10328 — Combinatorial Hirzebruch-Riemann-Roch & Serre Duality for Frobenius Quotients (`arXiv:2607.26176`, Cycle #776)

- **Date:** 2026-12-05
- **Paper:** *A Riemann-Roch theorem for Frobenius quotients*, `arXiv:2607.26176` (`Combinatorial Intersection Theory, Frobenius Rings & Riemann-Roch`)
- **Contribution:** [#9866 — `contributions/2026-12-05_frobenius_quotients_riemann_roch/NOTE.md`](../contributions/2026-12-05_frobenius_quotients_riemann_roch/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10358` | **Lemma ID:** `LEM-2026-12-05-333316135`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_frobenius_quotients_riemann_roch.py`, `-W error`, 56 exact P^d-Todd-Snapper/Serre-duality checks, sha256 `bda3538bc8cf725b85e834aa4e4af022b17d50a06f0b7249b820f0a307913cf3`) + Lean 4.36.0 (`FrobeniusQuotientsRiemannRoch.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `bda3538bc8cf725b85e834aa4e4af022b17d50a06f0b7249b820f0a307913cf3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Combinatorial HRR criterion (`intro_thm:Chern character descends`): T^u |-> exp(partial_u) is an isomorphism iff differential equivalence f = td * g holds.
- Induced K-ring operations (`intro_thm:Operators`): equips Riemann-Roch pairs (K_f, A_g) with Chern classes, lambda-ring, det, and Todd operators.
- Combinatorial Serre duality (`intro_thm:Serre-duality`): yields unique dualizing class omega with chi_f(xi) = (-1)^d chi_f(omega * xi^v).
