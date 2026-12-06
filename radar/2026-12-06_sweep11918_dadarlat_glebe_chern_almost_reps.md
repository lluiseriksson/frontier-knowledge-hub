# Sweep #11918 — Chern Classes and K-Theoretic Classification of Almost Representations (`arXiv:2509.23950`, Cycle #1031)

- **Date:** 2026-12-06
- **Paper:** *On Chern classes of almost representations*, `arXiv:2509.23950` (`Operator Algebras, Group Cohomology & K-Theory of Almost Representations`)
- **Contribution:** [#11187 — `contributions/2026-12-06_dadarlat_glebe_chern_almost_reps/NOTE.md`](../contributions/2026-12-06_dadarlat_glebe_chern_almost_reps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11948` | **Lemma ID:** `LEM-2026-12-06-333316390`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dadarlat_glebe_chern_almost_reps.py`, `-W error`, 32 checks: exact rational Newton Chern class/character identities & virtual H^6 (c_1=c_2=0, c_3 != 0) checks) + Lean 4.36.0 (`DadarlatGlebeChernAlmostReps.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6e18a007e6112c6110173f3b9b9b7cdbed75e7aae105b6568e8e36f6dd8e1f19`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Chern Character & Classification: computes c_1 and ch(E_rho^Y) via local 2-cocycles and classifies almost representations of residually finite amenable groups via K^0(B Gamma).
- Pure Higher-Degree Obstructions: constructs explicit almost representations on H_3 x H_3 with c_1=c_2=0 and non-zero c_3 in H^6(Gamma, Z).
