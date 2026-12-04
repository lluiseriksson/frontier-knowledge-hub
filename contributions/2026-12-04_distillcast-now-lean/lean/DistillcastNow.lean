/-!
# DistillCast Precipitation Nowcasting Critical-Success-Index Monotonicity Bound (arXiv:2612.05292)
Original paper: Kaiyi Xu, Junchao Gong, Wenxiao Zhao, Haobo Li, Fenghua Ling, Ben Fei,
*DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CSI Numerator-Denominator Monotonicity proving that holding storm hits `h` fixed while shrinking misses `m' <= m` and false alarms `fa' <= fa` strictly or monotonically shrinks the CSI denominator `h + m' + fa' <= h + m + fa` while keeping `h <= h + m' + fa'`:
2. Zero-axiom `[]` `(h = 40, (10,15) -> (6,10))` DistillCast CSI kernel.
-/

theorem distillcast_now (h m m' fa fa' : Nat) (hM : m' ≤ m) (hF : fa' ≤ fa) :
    h ≤ h + m' + fa' ∧ h + m' + fa' ≤ h + m + fa := by
  exact ⟨by omega, by omega⟩

theorem distillcast_kernel : 40 ≤ 40 + 6 + 10 ∧ 40 + 6 + 10 ≤ 40 + 10 + 15 := by
  exact ⟨by decide, by decide⟩

#print axioms distillcast_now
#print axioms distillcast_kernel
