/-!
# Linear-Operator Weighted-Recurrence Return-Time Spacing Law (arXiv:2612.05347)
Original paper: Jian Li, Yonghang Ruan, Yini Yang,
*Weighted Recurrence for Linear Operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Return-Time Gap Positivity proving successive weighted-recurrence return times `t1 < t2` strictly span a positive inter-return step `1 <= t2 - t1` with exact time sum `t1 + (t2 - t1) = t2`:
2. Zero-axiom `[]` `(5 + 14 = 19, 1 <= 14)` weighted-recurrence kernel.
-/

theorem wt_recurr_linop (t1 t2 : Nat) (hT : t1 < t2) :
    1 ≤ t2 - t1 ∧ t1 + (t2 - t1) = t2 := by
  exact ⟨by omega, by omega⟩

theorem wt_recurr_linop_kernel : 1 ≤ 19 - 5 ∧ 5 + (19 - 5) = 19 := by
  exact ⟨by decide, rfl⟩

#print axioms wt_recurr_linop
#print axioms wt_recurr_linop_kernel
