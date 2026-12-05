# Sweep #10321 — Positive Quantum Bruhat Graph Formula for Minuscule 3-Point KGW Invariants (`arXiv:2608.00359`, Cycle #769)

- **Date:** 2026-12-05
- **Paper:** *Explicit description of certain 3-point K-theoretic Gromov-Witten invariants for flag manifolds*, `arXiv:2608.00359` (`Quantum K-Theory, Flag Manifolds & Quantum Bruhat Graphs`)
- **Contribution:** [#9859 — `contributions/2026-12-05_naito_sagaki_kgw_minuscule/NOTE.md`](../contributions/2026-12-05_naito_sagaki_kgw_minuscule/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10351` | **Lemma ID:** `LEM-2026-12-05-333316128`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_naito_sagaki_kgw_minuscule.py`, `-W error`, 2288 exact QBG(S_3,S_4)/minuscule-coroot/divisor-axiom checks, sha256 `063c5f9b2ec796ca1c286e1a36972c1d4d4cf6f5acc69650395de89af6be2922`) + Lean 4.36.0 (`NaitoSagakiKgwMinuscule.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `063c5f9b2ec796ca1c286e1a36972c1d4d4cf6f5acc69650395de89af6be2922`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sign-free minuscule KGW formula (`ithm:minuscule`): proves positivity of 3-point KGW invariants for Weyl orbits of minuscule fundamental weights.
- Generalized quantum Chevalley (`ithm:gchevalley`): expands O(-lambda) * O^w in QK_T(G/B) over reflection-ordered QBG(W) paths.
- Minuscule divisor axiom (`ithm:gdivisor`): extends quantum K-theory divisor reduction whenever <lambda, d> = 0.
