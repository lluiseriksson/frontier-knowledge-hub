# Sweep #10307 — Failure of Compact Generation for Localizing Motives Mot_R^{loc} (`arXiv:2608.10681`, Cycle #755)

- **Date:** 2026-12-05
- **Paper:** *Mot^{loc} is not compactly generated*, `arXiv:2608.10681` (`Noncommutative Motives, Localizing Invariants & Efimov Rigidity`)
- **Contribution:** [#9845 — `contributions/2026-12-05_mot_loc_non_compact/NOTE.md`](../contributions/2026-12-05_mot_loc_non_compact/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10337` | **Lemma ID:** `LEM-2026-12-05-333316114`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mot_loc_non_compact.py`, `-W error`, 208 exact square-zero/Hochschild/C_n-trace checks, sha256 `3a912dbed805684dd8d43c7635656e3bb03c8a782a2ee85d56d209929e13e4b6`) + Lean 4.36.0 (`MotLocNonCompact.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3a912dbed805684dd8d43c7635656e3bb03c8a782a2ee85d56d209929e13e4b6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Absolute non-compact-generation (`Ramzi`): settles Blumberg-Gepner-Tabuada compact generation negatively for R = S and all R with R_Q != 0.
- Hochschild C_n-trace obstruction: HH(R (+) Sigma R / R) splits off R[S^1], contradicting Mathew's trivial S^1-action for dualizable rational motives.
- Efimov rigidity bridge: proves filtered colimits cannot reconstruct non-trivial circle actions from dualizable pieces.
