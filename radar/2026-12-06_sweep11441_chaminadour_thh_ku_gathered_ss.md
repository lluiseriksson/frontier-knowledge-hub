# Sweep #11441 — Topological Hochschild Homology of Connective K-Theory via Gathered Bockstein Spectral Sequences (`arXiv:2511.02346`, Cycle #999)

- **Date:** 2026-12-06
- **Paper:** *A computation of THH_*(ku) using a gathered spectral sequence*, `arXiv:2511.02346` (`Algebraic Topology, Topological Hochschild Homology & Spectral Sequences`)
- **Contribution:** [#10779 — `contributions/2026-12-06_chaminadour_thh_ku_gathered_ss/NOTE.md`](../contributions/2026-12-06_chaminadour_thh_ku_gathered_ss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11471` | **Lemma ID:** `LEM-2026-12-06-333316358`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_chaminadour_thh_ku_gathered_ss.py`, `-W error`, 100 checks) + Lean 4.36.0 (`ChaminadourThhKuGatheredSs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e621b117647ab64db269a32c43116884ebd63ea013c7e8894ec4280f164239ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Gathered Spectral Sequences of Exact Couples (Section 3): proves exact page-by-page correspondence between differentials in step-skipped v_1 and base u Bockstein spectral sequences.
- Complete Computation of THH_*(ku) (Sections 4-5): determines THH_*(ku) completely in terms of divided power, exterior, and truncated polynomial algebras using THH_*(ell; HZ_{(p)}) -> THH_*(ku; ku/v_1).
