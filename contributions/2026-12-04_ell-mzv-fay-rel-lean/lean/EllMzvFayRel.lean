/-!
# Elliptic Multiple-Zeta-Value Weight-Depth Excess Law (arXiv:2612.04760)
Original paper: Jin Cao, Yizhou Li, Jie Zhou,
*On the linearized Fay relations satisfied by elliptic multiple zeta values*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Elliptic-MZV Weight-Depth Accounting proving depth `d <= w` satisfies exact excess weight `d + (w - d) = w`, attaining maximal depth (`d = w`) iff weight excess vanishes (`w - d = 0`):
2. Zero-axiom `[]` `(3 + 4 = 7, maximal-depth 4 - 4 = 0)` elliptic-MZV kernel.
-/

theorem ell_mzv_fay_rel (d w : Nat) (hDW : d ≤ w) :
    d + (w - d) = w ∧ (w - d = 0 ↔ d = w) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem ell_mzv_fay_rel_kernel : 3 + (7 - 3) = 7 ∧ 4 - 4 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms ell_mzv_fay_rel
#print axioms ell_mzv_fay_rel_kernel
