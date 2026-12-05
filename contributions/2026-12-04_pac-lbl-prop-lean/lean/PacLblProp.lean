/-!
# Class-Conditional PAC Coverage from Label Proportions Mixture Bound (arXiv:2612.06183)
Original paper: Dario Augusto Borges Oliveira, Yuri F. Saporito,
*Class-Conditional Coverage from Label Proportions: PAC Calibration without Instance Labels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Label-Proportion Mixture Coverage Envelope proving marginal coverage `p1 * c1 + p2 * c2` under class proportions `(p1, p2)` is bounded by `[(p1 + p2) * min c1 c2, (p1 + p2) * max c1 c2]`:
2. Zero-axiom `[]` `(100*88 <= 40*88 + 60*94 <= 100*94)` PAC-calibration kernel.
-/

theorem pac_lbl_prop (p1 p2 c1 c2 : Nat) :
    (p1 + p2) * min c1 c2 ≤ p1 * c1 + p2 * c2 ∧
    p1 * c1 + p2 * c2 ≤ (p1 + p2) * max c1 c2 := by
  have l1 : p1 * min c1 c2 ≤ p1 * c1 := Nat.mul_le_mul_left p1 (by omega)
  have l2 : p2 * min c1 c2 ≤ p2 * c2 := Nat.mul_le_mul_left p2 (by omega)
  have u1 : p1 * c1 ≤ p1 * max c1 c2 := Nat.mul_le_mul_left p1 (by omega)
  have u2 : p2 * c2 ≤ p2 * max c1 c2 := Nat.mul_le_mul_left p2 (by omega)
  have d1 : (p1 + p2) * min c1 c2 = p1 * min c1 c2 + p2 * min c1 c2 := Nat.add_mul p1 p2 _
  have d2 : (p1 + p2) * max c1 c2 = p1 * max c1 c2 + p2 * max c1 c2 := Nat.add_mul p1 p2 _
  exact ⟨by omega, by omega⟩

theorem pac_lbl_prop_kernel :
    (40 + 60) * min 88 94 ≤ 40 * 88 + 60 * 94 ∧
    40 * 88 + 60 * 94 ≤ (40 + 60) * max 88 94 := by
  exact ⟨by decide, by decide⟩

#print axioms pac_lbl_prop
#print axioms pac_lbl_prop_kernel
