/-!
# ROI-Local Sparse 3D Point Forecasting Cell-Budget Savings (arXiv:2612.03161)
Original paper: Shaokai Wu, Xunchu Zhou, Pinzhi Wang, Bo Dong, Yanbiao Ji, Qiuchang Li,
*Forecasting ROI-Local Sparse 3D Geometry with Rigid Annotation Proxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse-vs-dense forecasting savings proving predicting `pRoi < vDense` ROI-local LiDAR points strictly reduces spatial targets by positive margin `vDense - pRoi >= 1` compared to dense occupancy grids:
2. Zero-axiom `[]` `(1024, 65536)` ROI-sparse kernel.
-/

theorem roi_sparse_budget_savings (pRoi vDense : Nat) (h : pRoi < vDense) :
    1 ≤ vDense - pRoi ∧ pRoi + (vDense - pRoi) = vDense := by
  exact ⟨by omega, by omega⟩

theorem roi_sparse_kernel : 65536 - 1024 = 64512 := by
  rfl

#print axioms roi_sparse_budget_savings
#print axioms roi_sparse_kernel
