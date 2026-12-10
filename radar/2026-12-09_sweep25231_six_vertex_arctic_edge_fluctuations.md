# Sweep #25231 — Arctic edge fluctuations of the domain-wall six-vertex model (`arXiv:2612.09921`, Cycle #2775)

- **Date:** 2026-12-09
- **Paper:** *Arctic edge fluctuations of the domain-wall six-vertex model*, `arXiv:2612.09921` (`Statistical Mechanics & Integrable Systems, Domain-Wall Six-Vertex Model (math.PR, math-ph)`)
- **Contribution:** [#22795 — `contributions/2026-12-09_six_vertex_arctic_edge_fluctuations/NOTE.md`](../contributions/2026-12-09_six_vertex_arctic_edge_fluctuations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25136` | **Verifier SHA-256:** `1cc825e1f2d62cecea01700e54b9aadff9fc83470bad4e40f061af24569c47de`
- **Verification:** **CLEAN PASS** — `python -W error verify_six_vertex_arctic.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SixVertexArcticEdge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering anisotropy Delta in [-1..0], crossing involution (e^lam-1)(e^Lam-1)=c^2/b^2, DWBC Z_2=7801/6400, and Legendre envelope minima
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_upper_square_identity, involutionCleared_unit_diag, and partitionZ2_monotone_c (ALL_ZERO_BAD)
