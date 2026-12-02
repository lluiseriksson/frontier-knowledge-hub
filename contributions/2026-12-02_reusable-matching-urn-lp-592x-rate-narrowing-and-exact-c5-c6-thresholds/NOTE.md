# Optimal Deterministic Matching of Reusable Resources: `5.92x` Narrowing of Proposition `prop:rate`, Universal Urn-LP Primal-Dual Tightness, and Exact $c=5, 6$ Thresholds

## Original Author Attribution & Provenance

- **Source paper:** Pratik Chowdhury (National Institute of Technology Durgapur), *"Optimal Deterministic Matching of Reusable Resources"*, [arXiv:2612.01684](https://arxiv.org/abs/2612.01684) (2026).
- **Original author's core contributions (strictly credited to Pratik Chowdhury):**
  - The deterministic `Urn-Balance` algorithm achieving the optimal deterministic competitive ratio $\alpha_c = 1 - (1 + 1/c)^{-c}$ for reusable resources with minimum inventory $c = \min_i c_i$, arbitrary vertex weights, multi-unit demands with partial fulfillment, and product-dependent durations (via the ordered-level lemma and exact primal-dual Urn LP $\Lambda(c)$).
  - Random-duration extension $\alpha_c(\kappa) = 1 - (1 + \kappa/c)^{-c}$ with regularity $\kappa$, memoryless duration barrier $\kappa(\varphi) \le \frac{1}{1+q}$, and closed-form solution $\alpha^* = 1 - \frac{1}{4}e^{4/e-1} \approx 0.5994$ of the periodic-reranking gain LP with matching dual measure.

## Our Author-Notifiable `5.92x` Rate Narrowing & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **`5.92x` Narrowing of Proposition `prop:rate` (line 383):**
   - Chowdhury proves $1 - \frac{1}{e} - \frac{1}{ec} \le \alpha_c \le 1 - \frac{1}{e} - \frac{1}{6ec}$ (error interval width $\frac{5}{6ec} \approx \frac{0.8333}{ec}$).
   - We tighten **both** endpoints to their exact sharp constants for all $c \ge 1$:
     $$1 - \frac{1}{e} - \frac{1}{2ec} \;<\; \alpha_c \;\le\; 1 - \frac{1}{e} - \frac{e - 2}{2ec} \;<\; 1 - \frac{1}{e} - \frac{1}{3ec},$$
     - tightening the lower error by **`2x`** (`1/(ec) -> 1/(2ec)`, asymptotically exact!),
     - tightening the upper error by **`2.155x`** (`1/(6ec) -> (e-2)/(2ec)`, exact equality at $c=1$; rational `1/(3ec)` is `2x` tighter),
     - and slashing the total sandwich width by **`5.92x`** (from $\frac{5}{6ec}$ to $\frac{3-e}{2ec}$)!
   - The lower bound follows from the elementary positive polynomial certificate
     $$\frac{\ln(1+x)}{x} + \ln\!\left(1 + \frac{x}{2}\right) - 1 \;\ge\; \frac{5}{24}x^2(1-x) + x^4\left(\frac{59}{320} - \frac{x}{6}\right) > 0 \qquad \forall x = \frac{1}{c} \in (0, 1],$$
     formally proved in Lean (`prop_rate_592x_narrowing_polynomial_certificate`).
2. **Universal Urn-LP Primal-Dual Tightness, Regularity & Sharp Thresholds (`ReusableMatchingUrnLPSharp.lean`):**
   - `urn_lp_dual_sum_and_averaging_identity` & `urn_lp_general_dual_cancellation_coeff`: universal inductive proofs for all $c \ge 1$ and arbitrary regularity $\kappa$ that $\sum_{n=0}^c y_n = 1$, $B_n(\psi_c) = \alpha_c(\kappa)$ for every $n = 0,\dots,c$, and $\sum_{n=0}^c y_n B_n(\psi) = \alpha_c$ for EVERY $\psi$.
   - `two_point_regularity_three_fourths_and_memoryless_barrier`: universal SOS proof $1 - \varepsilon + \varepsilon^2 = \frac{3}{4} + (\varepsilon - \frac{1}{2})^2 \ge \frac{3}{4}$ and geometric memoryless barrier telescoping (`prop:barrier`).
   - `reusable_matching_sharp_thresholds_witness` (axiom-free): exact certification of the sharp $c = 5$ threshold for two-point durations ($\left(\frac{19}{16}\right)^4 < 2 < \left(\frac{23}{20}\right)^5$) and the exact $c = 6$ overtaking threshold against periodic reranking ($\alpha_5 = \frac{4651}{7776} < \alpha^* \in (0.59939, 0.59940) < \alpha_6 = \frac{70993}{117649}$).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_reusable_matching_urn_lp_sharp.py`](src/verify_reusable_matching_urn_lp_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: f61a0a9e95f2f48e`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/ReusableMatchingUrnLPSharp.lean`](lean/ReusableMatchingUrnLPSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
