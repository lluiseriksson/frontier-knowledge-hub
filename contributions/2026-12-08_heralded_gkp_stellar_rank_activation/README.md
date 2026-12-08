# Research Pack: arXiv:2612.10889 (`HeraldedGkpStellarRankActivation`)

- **Paper:** `arXiv:2612.10889` (`quant-ph`)
- **Title:** Resource-Aware Optimization for Heralded GKP State Generators
- **Authors:** Marc Fernández, Rohit Sarma Sarkar, Santiago Rodrigo, Carmen G. Almudéver
- **Sweep / Cycle:** `SW=19958` / `Cycle #1951` / `OPP-2026-12-08-19988`

## Summary of Exact-Q & Constructive Lean Content
We formalize the algebraic rank, Hessian coordinate-activation, and stellar-parity inequalities characterizing heralded photonic GKP core-state generation (`thm:saturation`, `prop:two_modes`, `lem:activation`, `lem:concentration`): exact active-coordinate indicators ($s_{jl}$ active iff $n_j, n_l \ge 1$ for $j \neq l$; $s_{jj}$ active iff $n_j \ge 2$), Jacobian rank cap $\operatorname{rank} J_{\mathbf n} \le N - n_j + 1$, two-control-mode saturation $\min(T, 3)$, and quadratic parity-locked stellar bounds $\lfloor N/2 \rfloor$ in pure-stdlib exact combinatorial Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_heralded_gkp_stellar_rank_activation.py` — Pure-stdlib exact photonic-Fock / rank-bound verifier.
- `lean/HeraldedGkpStellarRankActivation.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
