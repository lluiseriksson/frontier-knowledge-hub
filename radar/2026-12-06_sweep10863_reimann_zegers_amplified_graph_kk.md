# Sweep #10863 — Unital Sink Splittings C*(Gamma\{v_s}) -> C*(Gamma) for Amplified Graph C*-Algebras & Gr_q(2,4) (`arXiv:2604.04597`, Cycle #866)

- **Date:** 2026-12-06
- **Paper:** *On split exact sequences and KK-equivalences of amplified graph C*-algebras*, `arXiv:2604.04597` (`Graph C*-Algebras, KK-Theory Equivalences & Quantum Flag Manifolds`)
- **Contribution:** [#10314 — `contributions/2026-12-06_reimann_zegers_amplified_graph_kk/NOTE.md`](../contributions/2026-12-06_reimann_zegers_amplified_graph_kk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10893` | **Lemma ID:** `LEM-2026-12-06-333316225`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_reimann_zegers_amplified_graph_kk.py`, `-W error`, 220 exact sink-reachability/Cuntz-Krieger/splitting checks, sha256 `ddce0173f8c5fae219236317e1bf1597b3d0b553dbff68fa126dee0f335e7917`) + Lean 4.36.0 (`ReimannZegersAmplifiedGraphKk.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ddce0173f8c5fae219236317e1bf1597b3d0b553dbff68fa126dee0f335e7917`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit sink splitting (Theorem thrm: expl_splitting): constructs unital *-homomorphism splittings sigma: C*(Gamma\{v_s}) -> C*(Gamma) under edge-reachability.
- Multi-sink iteration & KK-equivalence (Corollary cor: KK_equiv_graphs): gives explicit KK-equivalences with C^N for finite-vertex amplified acyclic/sink graphs.
- Quantum homogeneous applications: constructs explicit KK-equivalences for quantum Grassmannian Gr_q(2,4) and CP^1_q <-> CP^1.
