# Price of Ignorance in Pairwise-Independent Prophet Inequalities: Unique Global Optimality of $k = 5$ (`525/1109`), Global SOS Cubic Monotonicity, and Exact Golden-Ratio Secretary Closed Form

## Original Author Attribution & Provenance

- **Source paper:** Shaza Abdallah & David Wajc (Technion — Israel Institute of Technology), *"Price of Ignorance in Pairwise-Independent Prophet Inequalities"*, [arXiv:2612.01408](https://arxiv.org/abs/2612.01408) (2026).
- **Original authors' core contributions (strictly credited to Abdallah & Wajc):**
  - Proof that correlation-blind and correlation-aware competitive ratios coincide against the prophet (Theorem 1.1) and that the Price of Ignorance equals the competitive ratio (Theorem 1.2).
  - First separation of pairwise-independent from fully-independent prophet inequalities (`525/1109 \approx 0.4734 < 1/2`, Theorem 5.1) and improved correlation-blind randomized-threshold algorithms breaking $\sqrt{2}-1$ to $> 0.439$ (adversarial/almighty order) and breaking $1/2$ to $> 0.529$ (random-order prophet secretary).

## Our Formally Verified Algebraic Core & Structural Proofs (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Proof of Unique Global Optimality of $k = 5$ (`525/1109`) (`pairwise_prophet_unique_k5_upper_bound_525_1109`):**
   - Proved for **all** integers $k \ge 2$ via the exact cleared quartic factorization
     $$525k^2(k^2-k+1)\left(\frac{1109}{525} - \left(1 + \frac{k-1}{k^2} + \frac{k(k-1)}{k^2-k+1}\right)\right) = (k-5)(59k^3 - 289k^2 + 189k - 105) \ge 0$$
     that $k = 5$ uniquely maximizes Abdallah–Wajc's pairwise-independent upper-bound family (zero iff $k = 5$).
   - Certified the full finite-$q$ pairwise-independent distribution and exact backward-induction continuation values ($\mathbb{E}[\mathrm{ALG}] = 1$, $\mathbb{E}[\max V_i] = \frac{1109}{525} - \frac{25}{21}q$).
2. **Global SOS Positivity of the Threshold Cubic & Certified Rational Bounds (`randomized_threshold_cubic_global_strict_monotonicity`):**
   - Strengthened line 226's local $(0, 1)$ monotonicity check to the global SOS identity
     $$3 N'(S) = 3(3S^2 - 8S + 6) = (3S - 4)^2 + 2 \ge 2 > 0 \qquad \forall S \in \mathbb{R},$$
     and certified in pure $\mathbb{Q}$ via exact artanh series that $S_* \in (0.45631, 0.45632)$ and $c(S_*) \in (0.4391, 0.4392) > 0.439$.
3. **Exact Golden-Ratio Closed Form for the Prophet-Secretary Ratio (`prophet_secretary_golden_ratio_closed_form`):**
   - Proved algebraically that the prophet-secretary stationarity condition $S^2 - 6S + 4 = 0$ transforms under $\varphi = (1 - S/2)^{-1}$ into $\varphi^2 - \varphi - 1 = 0$, giving the exact closed form
     $$\alpha_{\mathrm{PS}}^* = \left(\varphi + 2\ln\varphi - \ln 2\right)^{-1} \in (0.52985, 0.52986) > 0.529,$$
     alongside the universal Bonferroni pairwise identity $2\sum_{i<j}p_ip_j \le (\sum p_i)^2$ (`bonferroni_pairwise_sum_squares_and_warmup_balance`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_pairwise_prophet_poi_sharp.py`](src/verify_pairwise_prophet_poi_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 1896179c81700fbf`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PairwiseProphetPoISharp.lean`](lean/PairwiseProphetPoISharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
