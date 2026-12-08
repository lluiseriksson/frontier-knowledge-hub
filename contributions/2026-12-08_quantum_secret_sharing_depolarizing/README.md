# Research Pack: arXiv:2612.10926 (`QuantumSecretSharingDepolarizing`)

- **Paper:** `arXiv:2612.10926` (`quant-ph`)
- **Title:** Noise-Aware Simulation and Finite-Check Analysis of Local-Operations Quantum Secret Sharing
- **Authors:** Kartick Sutradhar
- **Sweep / Cycle:** `SW=19951` / `Cycle #1944` / `OPP-2026-12-08-19981`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact quantum-information and noise-propagation identities for $d$-level Local-Operations Quantum Secret Sharing under depolarizing noise (`eq:psi1`, `eq:psi2`, `eq:reduced`, `eq:channel`, `eq:qnoise`): cyclic shift entanglement basis invariance keeping every marginal reduced state maximally mixed $\rho_{B_i} = I_d / d$, convex affine contraction under depolarizing noise $\mathcal{E}_p(\rho) = (1 - p)\rho + p \frac{I_d}{d}$ (composition $\mathcal{E}_{p_1} \circ \mathcal{E}_{p_2} = \mathcal{E}_{1 - (1-p_1)(1-p_2)}$), and the exact finite-check eavesdropper/noise detection rate $q_{\mathrm{ch}}(d, n, p) = \frac{d-1}{d}[1 - (1 - p)^n]$ together with Bernoulli union-bound ceilings $q_{\mathrm{ch}}(d, n, p) \le \frac{d-1}{d} \min(1, n p)$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_quantum_secret_sharing_depolarizing.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/QuantumSecretSharingDepolarizing.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
