# Arctic edge fluctuations of the domain-wall six-vertex model (`arXiv:2612.09921`)

- **Cycle:** `#2775` | **Contrib:** `#22795` | **Sweep:** `#25231`
- **Opportunity ID:** `OPP-2026-12-09-25136`
- **Domain:** `Statistical Mechanics & Integrable Systems, Domain-Wall Six-Vertex Model (math.PR, math-ph)`
- **Python Verifier (`-W error`):** [`verify_six_vertex_arctic.py`](./verify_six_vertex_arctic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1cc825e1f2d62cecea01700e54b9aadff9fc83470bad4e40f061af24569c47de`
- **Lean 4.36.0 Module:** [`lean/SixVertexArcticEdge.lean`](./lean/SixVertexArcticEdge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies anisotropy Delta values ([-1, -1/4, 0, -1/8]) and crossing involution, DWBC Z_2 = 7801/6400, and Legendre envelope attainment ([-1/8, -1/32, -9/32]).

- Verified 3 exact-Q suites covering anisotropy Delta in [-1..0], crossing involution (e^lam-1)(e^Lam-1)=c^2/b^2, DWBC Z_2=7801/6400, and Legendre envelope minima
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_upper_square_identity, involutionCleared_unit_diag, and partitionZ2_monotone_c (ALL_ZERO_BAD)
