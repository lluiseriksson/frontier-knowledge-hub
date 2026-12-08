# Cycle #2031 — Test-Time Visual Generation: Depth, Breadth & Hybrid Compute Frontier (`arXiv:2612.11710`)

- **Paper:** Shantanu Jaiswal, Mihir Prabhudesai, Nikash Bhardwaj, Zheyang Qin, Amir Zadeh, Chuan Li, Katerina Fragkiadaki, Deepak Pathak, *How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies*, [`arXiv:2612.11710`](https://arxiv.org/abs/2612.11710) (`cs.CV`, `cs.AI`, `cs.LG`, `cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_test_time_visual_scaling_tradeoffs.py`](./verify_test_time_visual_scaling_tradeoffs.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TestTimeVisualScalingTradeoffs.lean`](./lean/TestTimeVisualScalingTradeoffs.lean)

## Verified Core Results
1. **Budget-Constrained Expected Score & Best-of-$N$ Order-Statistic Monotonicity (`method.tex`):** Exact rational checks over discrete score distributions confirming Best-of-$(N+1)$ expected maximum strictly or weakly dominates Best-of-$N$ ($\mathbb{E}[\max_{1\le i\le N+1} S_i] - \mathbb{E}[\max_{1\le i\le N} S_i] \ge 0$) within compute cap $C(\pi, x) \le B_{\max}$.
2. **Depth–Breadth Hybrid Resource Decomposition:** Exact checks on compute $B_{\mathrm{comp}} = M \cdot D$, sequential critical-path depth $D_{\mathrm{seq}} \le B_{\mathrm{comp}}$, and effective throughput concurrency ratio $B_{\mathrm{comp}} / D_{\mathrm{seq}} = M \ge 1$.
