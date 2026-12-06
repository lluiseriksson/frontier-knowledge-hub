# Sweep #11922 — Open-Closed Maps and Hopf-Eta Twisting of Spectral Local Systems (`arXiv:2509.21483`, Cycle #1035)

- **Date:** 2026-12-06
- **Paper:** *Open-closed maps and spectral local systems*, `arXiv:2509.21483` (`Symplectic Topology, Floer Homotopy Theory & Algebraic K-Theory Traces`)
- **Contribution:** [#11191 — `contributions/2026-12-06_porcelli_smith_open_closed_spectral/NOTE.md`](../contributions/2026-12-06_porcelli_smith_open_closed_spectral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11952` | **Lemma ID:** `LEM-2026-12-06-333316394`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_porcelli_smith_open_closed_spectral.py`, `-W error`, 14 checks: exact Z[eta]/(2eta, eta^4) two-torsion unit & Z[Z/2]-twisted flow complex d^2=0 checks) + Lean 4.36.0 (`PorcelliSmithOpenClosedSpectral.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4b2c1e261c1f4e68f6f60481a758d8cfe37543b9934cb535c3471be66e03f0a4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Spectral Local Systems in Flow Categories: twists Floer flow modules by rank-1 BGL_1(R) spectral local systems via commutativity of Psi.
- Hopf-Eta Fundamental Class Shift: computes [(L, xi)] - [L] via Schlichtkrull's trace BGL_1(R) -> R, concentrating local-system dependence at prime 2 via eta.
