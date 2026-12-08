# Sweep #18677 — Maurer-Cartan dgLa AdS Linearized Einstein Decay & Dissipative BCs (`arXiv:2612.09801`, Cycle #1560)

- **Date:** 2026-12-08
- **Paper:** *Linear perturbations of Anti-de Sitter with dissipative boundary conditions*, `arXiv:2612.09801` (`Mathematical Physics & General Relativity / Conformal AdS Hyperbolic PDEs (math-ph, gr-qc, math.AP)`)
- **Contribution:** [#17410 — `contributions/2026-12-08_ads_dgla_dissipative_perturbations/NOTE.md`](../contributions/2026-12-08_ads_dgla_dissipative_perturbations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18707` | **Lemma ID:** `LEM-2026-12-08-333316919`
- **Verification:** **CLEAN PASS** — python -W error verify_ads_dgla_dissipative_perturbations.py -> CHECKS=302/302, OVERALL: ALL PASS; lean -DwarningAsError=true AdsDglaDissipativePerturbations.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0890f72a1a213120be2198387b9a2c3716a8c42f5ae8c2322234b1a218198daf`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact boundary matrix eigenvalue sweep across gauge c in (1/2, 1) verifying rank-10 k=1 Weyl signature (2 neg, 8 pos) requiring codimension-2 helicity +-2 projection pi_p
Exact constraint-propagation k=2 signature check proving all 9 boundary modes (3 dR + 6 Weyl) are strictly positive so zero auxiliary boundary conditions are needed
Exact rational Taylor bounds verifying frame/connection e^{-tau/64} damping overtakes Weyl inverse-polynomial (1+tau)^{-p/2} decay alongside Duhamel regularity conservation (s+a)+(p-a)=s+p
