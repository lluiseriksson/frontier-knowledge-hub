/-!
# L-TSF Logical Time-Series Lookback-Plus-Horizon Window Conservation (arXiv:2612.01977)
Original paper: Jianqi Zhang, Xingyu Zhang, Zeen Song, Fanjiang Xu, Wenwen Qiang,
*L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal forecasting-window accounting proving pairing positive historical lookback (`1 <= lIn`) and forecast horizon (`1 <= hOut`) yields total sequence window strictly exceeding each segment (`lIn < lIn + hOut ∧ hOut < lIn + hOut`):
2. Zero-axiom `[]` `(96, 24, 120)` L-TSF kernel.
-/

theorem ltsf_window_cons (lIn hOut : Nat) (hl : 1 ≤ lIn) (hh : 1 ≤ hOut) :
    lIn < lIn + hOut ∧ hOut < lIn + hOut := by
  exact ⟨by omega, by omega⟩

theorem ltsf_window_kernel : 96 + 24 = 120 := by
  rfl

#print axioms ltsf_window_cons
#print axioms ltsf_window_kernel
