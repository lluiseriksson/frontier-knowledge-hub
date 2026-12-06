# Sweep #10862 — Equivariant Efimov Theorem K(Shv_G(X, C)) ~= Gamma_{Br,c}^G(X, K_G C) & Crossed Products (`arXiv:2604.08066`, Cycle #865)

- **Date:** 2026-12-06
- **Paper:** *Bredon sheaf cohomology*, `arXiv:2604.08066` (`Equivariant Algebraic & Topological K-Theory, Bredon Sheaf Cohomology & Crossed Products`)
- **Contribution:** [#10313 — `contributions/2026-12-06_am_nikolaus_bredon_sheaf_cohomology/NOTE.md`](../contributions/2026-12-06_am_nikolaus_bredon_sheaf_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10892` | **Lemma ID:** `LEM-2026-12-06-333316224`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_am_nikolaus_bredon_sheaf_cohomology.py`, `-W error`, 31 exact finite-G orbit/Bredon Euler-characteristic and representation-ring checks, sha256 `679fc43f09a287a1e44a505dbfcbd21a66a17e75202452e9c87c599972ce603c`) + Lean 4.36.0 (`AmNikolausBredonSheafCohomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `679fc43f09a287a1e44a505dbfcbd21a66a17e75202452e9c87c599972ce603c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant Efimov & crossed products (Theorem thm:shvmot, Corollary coro:K-theory-crossed): identifies K(Shv_G(X, C)) and K^top(G >< C_0(X)) with Gamma_{Br,c}^G.
- Universal Orbit_G classification (Theorem thm:breeq): proves Fun^(2),(3)(LCHaus_G^op, Sp) ~= Fun(Orb_G^op, Sp) under G-open descent and cofiltered compact codescent.
- Orbit-type constructibility (Theorems thm:EX-constr, thm:mayeda): classifies E_X in Shv(X/G, Sp) on G-manifolds via Exit(X/G) -> Orb_G^op -> Sp.
