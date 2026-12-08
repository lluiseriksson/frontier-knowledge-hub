# Sweep #18147 — Gatheral's Conjecture U-Shape Equivalence, Likelihood-Ratio Monotonicity & Equal-Mean Projection (`arXiv:2612.07824`, Cycle #1475)

- **Date:** 2026-12-08
- **Paper:** *(Convex) Order Restored: Gatheral's Conjecture in Uncorrelated Models*, `arXiv:2612.07824` (`q-fin.MF / math.PR`)
- **Contribution:** [#16975 — `contributions/2026-12-08_gatheral_convex_order_uncorrelated/NOTE.md`](../contributions/2026-12-08_gatheral_convex_order_uncorrelated/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18177` | **Lemma ID:** `LEM-2026-12-08-333316834`
- **Verification:** **CLEAN PASS** — exact Q Bayes regression weights, 3-point -1/12/+1/12 counterexample & convex order verifier (SHA-256 `fc7effd91c44d596aee6b91b64202c1259f024b68729e10d36273f2fbb44c428`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Scale-uniform Bayes regression yields monotone conditional mean m_t(i) iff local volatility slice lambda_alpha(t,k) is U-shaped for all alpha > 0.
- Three-point law I_1 in {3/2, 2, 3}, V_1 in {2, 1, 2} creates exact exponent gaps -1/12 and +1/12 yielding U-shaped alpha=1 slice despite non-monotone m_1.
- Uncorrelated Markovian projection preserves E[I_T^LV] = E[I_T] and guarantees convex order I_T^LV <=_cx I_T under monotone m_t via backward Feynman-Kac sign.
