# Sweep #5179 — Mean-Field Critical Simulation: 3rd-Order EP & Kibble-Zurek (`arXiv:2612.05713`, Cycle #368)

- **Date:** 2026-12-04
- **Paper:** *Quantum computer simulation of critical mean-field systems: Third-order exceptional point and Kibble-Zurek mechanism*, `arXiv:2612.05713` (`cond-mat.stat-mech / quant-ph`)
- **Contribution:** [#5033 — `contributions/2026-12-04_critical_meanfield_ep3/NOTE.md`](../contributions/2026-12-04_critical_meanfield_ep3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5204` | **Lemma ID:** `LEM-2026-12-04-333315728`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact Q(i) & Q[tau] Wei-Norman / Sz.-Nagy verifier OVERALL: ALL PASS (SHA-256 `749745fcb93c28823af1bcac7aecebee9e499d0a7f498567546b5cb86335feeb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact SU(1,1) Heisenberg Casimir conservation d/dt[(H^2-L^2-D^2)/omega^2] == 0 (24 checks), pseudo-antisymmetry K M K = -M^T & M^3=(mu^2-4)M (6 checks), and exact Q[tau] Jordan nilpotency M^3=0 & U_EP(tau) exponential at mu=-2.
- Proved exact Q[tau] reciprocal trace Tr(U_EP^T U_EP) == 4*(1+2*tau^2)^2 - 1 and contraction Taylor excess cosh_4(2*tau) - nu = (2/3)*tau^4 >= 0.
- Verified SU(2) Gell-Mann lambda_{1,4,7} algebra in Wei-Norman decomposition (4 checks), exact 8x8 Sz.-Nagy unitary dilation U_8 U_8^dagger = I_8 in Q(i), and mean-field KZ scaling gamma_KZ = r/(r+2) across 13 ramps.
