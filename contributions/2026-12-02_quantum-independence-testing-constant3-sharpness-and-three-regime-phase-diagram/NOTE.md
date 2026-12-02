# User Batch A-3: Constructive Sharpness of Constant 3 in Product-Distance Comparison & Exact 3-Regime Phase Diagram for Quantum Independence Testing (`arXiv:2611.36524`)

- **Original Paper:** Zongxing Xiong, *An efficient quantum algorithm for independence testing*, `arXiv:2611.36524` (2026) (citing Batu et al., *FOCS* 2001 for the distance comparison $\delta_{\mathrm{prod}}(p) \le \|p - p_I \times p_J\|_1 \le 3\,\delta_{\mathrm{prod}}(p)$).
- **Attribution & Provenance:** The quantum independence tester achieving $\widetilde{O}(\max\{\sqrt{n}/\epsilon, \min((nm)^{1/3}/\epsilon^{4/3}, \sqrt{nm}/\epsilon)\})$ purified queries (`thm:independence`) and the gapped group-testing dual adversary (`lem:one-sided-count`) belong strictly to Zongxing Xiong (`arXiv:2611.36524`). The constructive sharpness family proving Batu et al.'s factor `3` is strictly optimal and the exact 3-regime phase diagram below are our independent verified contributions.

## Executive Summary of New Verified Results

1. **Constructive Sharpness Proof that Constant `3` in $\|p - p_I \times p_J\|_1 \le 3\,\delta_{\mathrm{prod}}(p)$ Is Strictly Optimal (Theorems 1 & 5):**
   Immediately following `thm:independence`, Xiong notes that converting between distance to the nearest product $\delta_{\mathrm{prod}}(p)$ and distance to the marginal product $\|p - p_I \times p_J\|_1$ incurs a factor-3 constant via Batu et al. (2001). We prove that **no constant $C < 3$ suffices**:
   - On $(k+1) \times (k+1)$ ($k \ge 3$, $0 < \varepsilon \le 1/k^2$), set $a = b = (\frac{1}{k}, \dots, \frac{1}{k}, 0)$ and $p = a \times b - \varepsilon \mathbf{e}_{0,0} + \varepsilon \mathbf{e}_{k,k}$.
   - Exact cell-by-cell summation (proved universally in Lean 4, `constant_three_exact_cell_sum_identity`) gives $\|p - a \times b\|_1 = 2\varepsilon$ and
     $$\|p - p_I \times p_J\|_1 = 2\varepsilon\left(3 - \frac{2}{k} - \varepsilon\right) \implies \frac{\|p - p_I \times p_J\|_1}{\delta_{\mathrm{prod}}(p)} \ge 3 - \frac{2}{k} - \varepsilon \xrightarrow{k\to\infty,\,\varepsilon\to 0} 3!$$
   - Already at $k = 20, \varepsilon = 1/4000$, the ratio exceeds $2.89975 > 2.89$ (kernel-certified ZERO-AXIOM).

2. **Exact 3-Regime Query-Complexity Phase Diagram of Theorem `thm:independence` (Theorems 2–4):**
   Clearing 6th powers yields the exact sharp regime crossovers of $\max\{\frac{\sqrt{n}}{\epsilon}, \min(\frac{(nm)^{1/3}}{\epsilon^{4/3}}, \frac{\sqrt{nm}}{\epsilon})\}$:
   - **Regime I** ($\epsilon \le (nm)^{-1/2}$): $\frac{\sqrt{nm}}{\epsilon}$ dominates;
   - **Regime II** ($(nm)^{-1/2} < \epsilon < \frac{m}{\sqrt{n}}$): $\frac{(nm)^{1/3}}{\epsilon^{4/3}}$ dominates (novel quantum speedup regime);
   - **Regime III** ($\epsilon \ge \frac{m}{\sqrt{n}}$, nonempty iff $m < \sqrt{n}$): $\frac{\sqrt{n}}{\epsilon}$ dominates!
   - Also formally certifies $\xi = 1 + (B - t)/g \ge 2$ in `lem:one-sided-count`.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_quantum_independence_sharpness.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `QuantumIndependenceSharpness.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate).
