# Selection-Valid Tail Index Inference under Second-Order Bias (arXiv:2612.08077)

- **Source:** arXiv:2612.08077 (*Selection-valid inference for the tail index under second-order bias without estimating the second-order parameter*)
- **Python verifier:** [verify_selection_valid_tail_index_union_band.py](verify_selection_valid_tail_index_union_band.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [SelectionValidTailIndexUnionBand.lean](lean/SelectionValidTailIndexUnionBand.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact bias factor characterization (`lem:beta`): $\beta(\rho, \rho')/\beta_{\mathrm{Hill}}$ equals $(1 - \rho')(\rho' - \rho)/[\rho'(1 - \rho - \rho')]$, vanishing at $\rho' = \rho$, strictly negative for over-correction ($\rho < \rho' < 0$), and strictly inside $(0, 1)$ with margin $a(1+2b)$ for under-correction ($\rho' < \rho < 0$).
2. Finite-mesh union band coverage bounds (`thm:union`, `thm:uniform`, `cor:uniform`, `prop:tight`): $1 - \varphi_{\mathcal{M}} \ge 1 - \pi_1 - \pi_L \ge 1 - \alpha - \frac{1}{2}(q_1 + q_L)$, with one-sided endpoint calibration restoring $1 - \alpha$ uniformity across the entire range.
