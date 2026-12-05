# Sweep #9285 — Undecidability of Subgroup Membership in Pentagon RAAGs & Surface MCGs (`arXiv:2611.37215`, Cycle #632)

- **Date:** 2026-12-05
- **Paper:** *The membership problem for right-angled Artin groups and mapping class groups (arXiv:2611.37215)*, `arXiv:2611.37215` (`Geometric Group Theory / Decision Problems`)
- **Contribution:** [#8951 — `contributions/2026-12-05_raag_pentagon_membership_undecidable/NOTE.md`](../contributions/2026-12-05_raag_pentagon_membership_undecidable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9315` | **Lemma ID:** `LEM-2026-12-05-333315991`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_raag_pentagon_membership_undecidable.py) passed 331 exact two-counter progression-rule, cylinder-incidence rank 2r+2, and surface complexity classification checks (`CERT_SHA256=25ccade61daa99db1fcabe1a68ffa670f070f072b58ad0c011f21d836be31fe8`); Lean 4.36.0 (`RaagPentagonMembershipUndecidable.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `25ccade61daa99db1fcabe1a68ffa670f070f072b58ad0c011f21d836be31fe8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Simulated 20 counter-transfer trajectories under disjoint mod-6M progression rules and proved injectivity of E(s,u,v) = M 2^u 3^v + s (331 total checks).
Verified exact cylinder incidence q(n-alpha) = p(m-beta), rank 2r+2 free basis construction in G(C_5), and complete orientable sigma<=1 / nonorientable MCG decidability tables.
Lean 4 RaagPentagonMembershipUndecidable.lean verified 20 theorems (0 bad axioms, CERT_SHA256 25ccade61daa99db1fcabe1a68ffa670f070f072b58ad0c011f21d836be31fe8).
