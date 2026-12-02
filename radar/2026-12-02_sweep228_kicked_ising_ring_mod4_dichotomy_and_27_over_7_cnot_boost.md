# Sweep #228 — Extracting Operational Entanglement from a Noise-Protected Kicked Ising Ring (`arXiv:2611.33421`)

- **Date (UTC):** 2026-12-02T05:22:21Z
- **Original authors:** Bhavay Tyagi, Eric R. Bittner & Kevin E. Bassler ([arXiv:2611.33421](https://arxiv.org/abs/2611.33421))
- **Contribution:** `contributions/2026-12-02_kicked-ising-ring-entanglement-extraction-mod4-dichotomy-and-27-over-7-cnot-heralding-boost` (#206)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 1f1c3d5144f0f3f0`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `3` axiom-free):**
  - Exact Burnside binary-bracelet counts $N_L = 6, 13, 30, 78, 224, 687, 2250$ for $L=4..16$.
  - Universal Mod-4 dichotomy: $L=4k$ gives rank-2 $f(L)=\frac{L}{L+2}$, while $L=4k+2$ suffers incoherent $|00\rangle,|11\rangle$ leakage giving rank-3 $f(L)=\frac{L}{L+4}$, proving strict non-monotonicity $f(4k) > f(4k+2)$ for all $k\ge 1$.
  - Strict uniqueness of $(10101, 10101)$ among all 1,024 CNOT records on $L=12$ and zero-hardware-cost **`27/7x` (~3.86x)** heralding boost (`8/1,024` quantum records, $p_{\mathrm{tot}}=9/448$, $F_{\mathrm{avg}}=67/81$; top-4 records give `16/7x`, $p=1/84$, $F_{\mathrm{avg}}=7/8$).
  - Universal Lindblad covariance PSD equivalence $-1/(L-1) \le \xi \le 1$ and trace invariance.
