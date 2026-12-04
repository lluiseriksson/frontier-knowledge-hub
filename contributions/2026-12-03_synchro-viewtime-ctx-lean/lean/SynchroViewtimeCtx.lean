/-!
# Synchro View-Time Autoregression Bounded Context-Window Conservation (arXiv:2612.04228)
Original paper: Zun Wang, Yicong Hong, Chongjian Ge, Jialu Li, Sihui Ji, Yidong Huang,
*Synchro: Learning a Unified Video World Model with View-Time Autoregression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal view-time context-budget identity proving a `w`-chunk sliding window across `v` views (`w <= t`) saves exact `v * (t - w)` context chunks (`v*w + v*(t - w) = v*t`):
2. Zero-axiom `[]` 4-view 30-chunk Synchro kernel.
-/

theorem synchro_viewtime_window_savings (v w t : Nat) (hwt : w ≤ t) :
    v * w + v * (t - w) = v * t := by
  rw [← Nat.mul_add]
  have hs : w + (t - w) = t := by omega
  rw [hs]

theorem synchro_kernel : 4 * 8 + 4 * (30 - 8) = 4 * 30 := by
  rfl

#print axioms synchro_viewtime_window_savings
#print axioms synchro_kernel
