# Sweep #11434 — Four- and Ten-Dimensional Complex/Quaternionic Orientations in Orbi-K-Theory for Fragile Topological Phases and Brane Charges (`arXiv:2511.12720`, Cycle #992)

- **Date:** 2026-12-06
- **Paper:** *Orientations of Orbi-K-Theory measuring Topological Phases and Brane Charges*, `arXiv:2511.12720` (`Equivariant Homotopy Theory, Orbi-K-Theory & Topological Phases`)
- **Contribution:** [#10772 — `contributions/2026-12-06_sati_schreiber_orientations_orbi_k_theory/NOTE.md`](../contributions/2026-12-06_sati_schreiber_orientations_orbi_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11464` | **Lemma ID:** `LEM-2026-12-06-333316351`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_sati_schreiber_orientations_orbi_k_theory.py`, `-W error`, 72 checks) + Lean 4.36.0 (`SatiSchreiberOrientationsOrbiKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2290bf76e318e5040ae22a00e5facdc6c1e570d721f05bedc327ea4f8f5a3811`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cohomotopical Hopf Lifts & Unstable Orientations (Overview): proves fragile topological phases and probe brane charges require 4D/10D C/H-orientations in stable cohomology.
- Cohesive Orbi-Orientifold K-Theory Model: constructs twisted equivariant K-theory orientations and applies them to 2-band nodal-line gappings and M-string charges.
