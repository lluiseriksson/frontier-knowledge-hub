# Dynamic Feedback-Guided Anomaly Detection under Adaptive Threats

- **arXiv ID:** `2612.11099` (`cs.LG`)
- **Authors:** Ahamed Foisal, Mohamad Altrabulsi, Asif Tauhid, Sidahmed Benabderrahmane, Petko Valtchev, Talal Rahwan
- **Paper:** *Dynamic Feedback-Guided Anomaly Detection under Adaptive Threats*
- **Corpus Coordinates:** Batch 251 (`#1964`), `SW=19971`, `CN=18475`

## Summary of Verified Results

1. **Simplex-Weighted Anomaly Ensemble & Adaptive Similarity Bonus (`eq:pairwise`, `eq:sim`):**
   Pure-`Fraction` verification on simplex weights $\mathbf{w}_t \in \Delta^{M-1}$ proves bounded scoring $\min_m c_m(x) \le s_t(x) \le \max_m c_m(x)$, translation equivariance of feedback query centroids $\Gamma_{\mathrm{mean}}(M_t)$, nonnegativity and strong convexity of quadratic L2 regularization $\frac{\lambda_{\mathrm{reg}}}{2}\|\mathbf{w}\|_2^2$ paired with exact pairwise preference margins, and monotonicity $\hat s_t(x) \ge s_t(x)$ for $\lambda_{\mathrm{sim}} \ge 0$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/FeedbackAnomalySimplexDetector.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for convex simplex combinations, pairwise score differences, L2 regularization monotonicity, similarity bonuses, and feedback query set truncation.

## Verification

- Python (`python -W error verify_feedback_anomaly_simplex_detector.py`): zero-float exact rational ensemble verification.
- Lean 4.36.0 (`lean/FeedbackAnomalySimplexDetector.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
