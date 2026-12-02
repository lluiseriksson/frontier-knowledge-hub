# Coefficient-Space Computation & Arithmetic Tensor Complexity (`arXiv:2612.00999`): Pure-Algebraic `Z[sqrt(2)]` SOS Proof of the DVR Diagonal Tensor Obstruction (`src:2.11` & `src:2.12`) & Exact Pell Copy-Cost Bounds

- **Original Paper:** Karthik Sheshadri, *"Coefficient-space computation and arithmetic tensor complexity: Deterministic algorithms, integral descent, and smoothability"*, [arXiv:2612.00999](https://arxiv.org/abs/2612.00999) (December 2026).
- **Author Attribution & Provenance:** All definitions, the Berkovich-seminorm spectrum framework, Theorem `src:2.11` ($\rho_V(\mathrm{diag}(\pi^{a_i}) \mid \mathrm{diag}(\pi^{b_j})) = \max\{1, \max_{\theta \in [0,1]} \sum \theta^{a_i} / \sum \theta^{b_j}\}$), and Example `src:2.12` ($T = \mathrm{diag}(1, \pi)$, $Q = \mathrm{diag}(1, \pi^2)$, $\rho_V(T \mid Q) = (1+\sqrt{2})/2$ while $\rho_K = \rho_k = 1$) belong exclusively to Karthik Sheshadri. Our contribution is a completely calculus-free, zero-`Classical.choice` Lean 4.36.0 algebraic proof in `Z[sqrt(2)]` (including an exact norm factorization proving strict inequality for all rational valuations $\theta \in \mathbb{Q}$) plus an exact pure-integer Pell-number certification of copy-cost lower bounds $c_V(n; T \mid Q) \ge \lceil ((1+\sqrt{2})/2)^n \rceil$ through $n = 30$ and general Theorem `src:2.11` pairs $(a, b)$.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/DVRDiagonalTensors.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM theorem, `< 3s`):

1. **`src_2_12_quadratic_ring_sos_identity`** (`[propext, Quot.sound]`) — Proves the exact sum-of-squares identity in `Z[sqrt(2)]` for ALL integers `u, v : Int` (encoding any rational valuation `theta = u / v`):
   $$(1 + \sqrt{2})(v^2 + u^2) - 2v(v + u) = (1 + \sqrt{2})\bigl(u - (\sqrt{2} - 1) v\bigr)^2,$$
   together with the exact quadratic norm factorization
   $$2(u^2 + v^2)^2 - (u^2 - 2uv - v^2)^2 = (u^2 + 2uv - v^2)^2 \ge 0,$$
   establishing $(1 + \theta)/(1 + \theta^2) \le (1 + \sqrt{2})/2$ purely algebraically without real analysis or calculus!
2. **`src_2_12_exact_attainment_and_field_endpoints`** (**ZERO AXIOMS** via `rfl`) — Certifies exact attainment $2(1 + \theta) = (1 + \sqrt{2})(1 + \theta^2)$ at $\theta = \sqrt{2} - 1$ in `Z[sqrt(2)]`, and exact ratio `1` at BOTH the residue field ($\theta = 0$) and fraction field ($\theta = 1$).
3. **`pell_power_norm_identity`** (`[propext, Quot.sound]`) — Proves inductively for ALL `n : Nat` that $(1 + \sqrt{2})^n = Q_n + P_n\sqrt{2}$ satisfies the exact Pell norm law $Q_n^2 - 2 P_n^2 = (-1)^n$.
4. **`dvr_diagonal_copy_cost_and_general_ab_cert`** (`rfl`, `0 Classical.choice`) — Certifies exact integer copy-cost lower bounds $c_V(1; T \mid Q) \ge 2$, $c_V(10; T \mid Q) \ge 7$, $c_V(20; T \mid Q) \ge 44$, and $c_V(30; T \mid Q) \ge 284$ via pure integer square inequalities, plus strict interior excess $> 1$ at $\theta = 1/2$ for all `1 <= a < b <= 8` in Theorem `src:2.11`.

## 2. Exact Zero-Float Verification (`src/verify_dvr_diagonal_tensors.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`, `< 1s`):
- Verifies the exact `Z[sqrt(2)]` SOS and norm-factorization identities across `252` rational grid points `(u, v)` (confirming strict inequality on `Q`).
- Computes exact Pell powers $(Q_n, P_n)$ and exact integer ceiling copy-cost lower bounds $c_V(n; T \mid Q) \ge \lceil((1+\sqrt{2})/2)^n\rceil$ for all `n = 1..30` (`c_lb(10) = 7`, `c_lb(20) = 44`, `c_lb(30) = 284`) plus Pell-convergent rational witnesses within `< 10^{-16}` of the optimum at `n = 12`.
- Audits `28` general Theorem `src:2.11` pairs `(a, b)` (`1 <= a < b <= 8`) plus a `3`-entry diagonal pair (`T = diag(1, pi, pi^2)`, `Q = diag(1, pi^3, pi^3)`, exact interior ratio `7/5` at `theta = 1/2` vs `1` at both field endpoints).
