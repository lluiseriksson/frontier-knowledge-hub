# Cycle #2145 — MGraph Collective Rendezvous Barrier & Critical Path Identity (`arXiv:2612.11421`)

- **Paper:** Yulong Ao et al., *MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training*, [`arXiv:2612.11421`](https://arxiv.org/abs/2612.11421) (`cs.AI`, `cs.DC`, `cs.PF`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_mgraph_collective_critical_path.py`](./verify_mgraph_collective_critical_path.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MgraphCollectiveCriticalPath.lean`](./lean/MgraphCollectiveCriticalPath.lean)

## Verified Core Results
1. **DAG Execution Gap & End-Time Conservation (`eq:gap`, `eq:recur`, `eq:step`):** Exact checks on $r_v = \max_{u \in \text{pred}(v)} e_u$, execution gap $g_v = s_v - r_v \ge 0$, end time $e_v = r_v + g_v + d_v = s_v + d_v$, and critical-chain telescoping $\sum_{v \in C}(d_v + g_v) = T_{\text{end}}$.
2. **Collective Rendezvous Wait & Post-Barrier Span (`eq:rendezvous`):** Exact verification that $\rho_K = \max_{p \in K} s_p$ gives $w_p = \rho_K - s_p \ge 0$, vanishing at the slowest arriving rank, and $s_p + w_p = \rho_K$.
