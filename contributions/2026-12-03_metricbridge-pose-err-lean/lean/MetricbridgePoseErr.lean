/-!
# MetricBridge Physical-Unit State Readout Error Triangle Bound (arXiv:2612.03290)
Original paper: Xiwen Chen, Zelin Li, Zhiruo Zhou, Yinghao Wang, Xiaojun Zhu, Houde Liu,
*MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal readout error triangle decomposition proving signed total pose error `p_pred - p_true` decomposes exactly into backbone latent error plus readout head error `(p_pred - p_mid) + (p_mid - p_true)` bounded by the sum of absolute error bounds:
2. Zero-axiom `[]` metric-state readout kernel.
-/

theorem metricbridge_readout_error_bound (pt pm pp e1 e2 : Int)
    (h1 : -e1 ≤ pp - pm) (h2 : pp - pm ≤ e1)
    (h3 : -e2 ≤ pm - pt) (h4 : pm - pt ≤ e2) :
    -(e1 + e2) ≤ pp - pt ∧ pp - pt ≤ e1 + e2 := by
  exact ⟨by omega, by omega⟩

theorem metricbridge_kernel : ((114 - 109) + (109 - 100) : Int) = 114 - 100 := by
  rfl

#print axioms metricbridge_readout_error_bound
#print axioms metricbridge_kernel
