# Cycle #2107 — TriviumDB Prefetch vs Adaptive Fetch Cost Bounds (`arXiv:2612.11517`)

- **Paper:** Wenxuan Xiao, Xu Cao, Chengcheng Li, *TriviumDB: Resource-Bounded Embedded Vector, Graph, and Document Storage for Agentic Data Engineering*, [`arXiv:2612.11517`](https://arxiv.org/abs/2612.11517) (`cs.DB`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_triviumdb_scan_breakeven_bounds.py`](./verify_triviumdb_scan_breakeven_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TriviumdbScanBreakevenBounds.lean`](./lean/TriviumdbScanBreakevenBounds.lean)

## Verified Core Results
1. **Prefetch vs Adaptive Cost Models (`execution.tex`):** Exact rational checks on $T_{\text{PF}}(s) = C_{\text{idx}}(sN) + sN(c_{\text{pld}} + c_{\text{vec}})$ and $T_{\text{AF}}(s, B) = C_{\text{nav}}(B) + B c_{\text{pld}} + \min(B, sB) c_{\text{vec}}$.
2. **Selectivity Clamping & Crossing Margin (`execution.tex`):** Exact proof that $\min(B, sB) = sB$ for $0 \le s \le 1$ and $B \ge 0$, and $T_{\text{AF}}$ dominates monotonically as selectivity $s$ increases cleanly past the crossing point!
