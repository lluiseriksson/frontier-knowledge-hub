# Sweep #10848 — Rational Formality of Height-n EML Diagrams, E_2 Spectral Sequence Collapse & Non-Q Obstructions (`arXiv:2604.22435`, Cycle #851)

- **Date:** 2026-12-06
- **Paper:** *On formality of diagrams of Eilenberg-MacLane spaces*, `arXiv:2604.22435` (`Rational Homotopy Theory, Eilenberg-MacLane Diagrams & Homotopy Colimits`)
- **Contribution:** [#10299 — `contributions/2026-12-06_solomadin_touze_eml_diagram_formality/NOTE.md`](../contributions/2026-12-06_solomadin_touze_eml_diagram_formality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10878` | **Lemma ID:** `LEM-2026-12-06-333316210`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_solomadin_touze_eml_diagram_formality.py`, `-W error`, 352 exact Cartan-Serre/Bousfield-Kan/Z[1/k!] checks, sha256 `fd58215dd9727d1625f5428a6f8932153b88ff6d8c80c8700ae7e99f40709021`) + Lean 4.36.0 (`SolomadinTouzeEmlDiagramFormality.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fd58215dd9727d1625f5428a6f8932153b88ff6d8c80c8700ae7e99f40709021`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal rational EML diagram formality (Theorem thmm:formQ): holds in cdga (n=1) and cdg Hopf algebras (n>=2) over any Q-algebra.
- Homotopy colimit collapse (Theorem thmm:rcollf): forces E_2-collapse of homology and cohomology Bousfield-Kan spectral sequences.
- Sharp non-Q obstruction & Z[1/k!] extension: formality fails whenever Q is not contained in k, though small-rank height 1,2 diagrams work over Z[1/k!].
