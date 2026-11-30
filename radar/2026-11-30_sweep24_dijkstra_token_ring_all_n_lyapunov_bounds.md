# Radar Sweep #24 — Unconditional All-$n$ Circular Lyapunov Proofs for Dijkstra's Token Ring (`no-way-labs/minimum-state-product`, Zenodo 24691249)

- **Date:** 2026-11-30
- **Source:** `no-way-labs/minimum-state-product` (`doi:10.5281/zenodo.24691249`, v1.2 — direct user-supplied Zenodo record #4).
- **Contribution Built:** Contribution #31 (`contributions/2026-11-30_dijkstra-token-ring-all-n-lyapunov-bounds/`), `OPP-2026-11-30-39`.

## Key Findings
1. **Unconditional All-$n$ Proof of `CUP-2` Ternary Strip ($M_n \le 4 \cdot 3^{n-2}$ for EVERY $n \ge 4$):** Discovered the exact 1-line circular edge potential $\Psi_{\mathrm{CUP2}}(x) = \mathbf{1}[x_0 \neq x_1] + \sum_{i=1}^{n-3} w_{\mathrm{mid}}(x_i, x_{i+1}) + w_{\mathrm{hi}}(x_{n-2}, x_{n-1}) + \mathbf{1}[(x_{n-1}, x_0) = (0, 0)]$ ($w_{\mathrm{mid}}(2,1)=2$, $w_{\mathrm{hi}}(0,0)=w_{\mathrm{hi}}(2,1)=0$). Proved $\Psi_{\mathrm{CUP2}} \ge 1$ with **exact equality** $\{x : \Psi_{\mathrm{CUP2}}(x) = 1\} = G_{\mathrm{CUP2}}$ (zero extra configs!), $\Delta \Psi_{\mathrm{CUP2}} \le 0$ across all 87 universal entries, zero deadlocks for all $n \ge 4$ via a 14-state stay-automaton fixed point, and zero cycles at $\Psi_{\mathrm{CUP2}} \ge 2$ (exact $\Delta = 0$ DAG depth $3n - 10$).
2. **Unconditional All-$n$ Proof of `prop:sol3v1-subset` ($M_n^{\mathrm{sub}} \le 2 \cdot 3^{n-1}$ for EVERY $n \ge 3$ under Arbitrary Subset Moves):** Discovered $\Psi_{\mathrm{sub}}(x) = w_0(x_0, x_1) + \sum_{i=1}^{n-2} \mathbf{1}[x_i \neq x_{i+1}] + \mathbf{1}[x_{n-1} \le x_0]$ ($w_0(1,0)=2$). Proved $\Psi_{\mathrm{sub}} \ge 1$, $\{\Psi_{\mathrm{sub}} = 1\} = G_{\mathrm{sub}} \cup \{(0^n)\}$, $\Delta \Psi_{\mathrm{sub}} \le 0$ on **every** nonempty subset move for **all** $n \ge 3$ via contiguous block-boundary decomposition, and zero cycles at $\Psi_{\mathrm{sub}} \ge 2$ via lockstep $\Delta = 0$ rigidity — beating Knuth's 1985 $3^n$ bound for every $n \ge 3$ (upgrading brute-force $n \le 13$).

## Verification Status
- **Lean 4.36.0 (`TokenRingAllNBounds.lean`):** `EXIT 0`, `-DwarningAsError=true`, 7/7 theorems (**6 zero-axiom**, 1 `[propext]`-only, `0 Classical.choice`, `0 Quot.sound`, `0 sorry`, `0 warnings`).
- **Python (`verify_token_ring_all_n.py`):** `python -W error`, AST-audited `0` floats/`0` `ast.Div`, `OVERALL: ALL PASS` (`SHA256-16: 69ba86479961c724`).
