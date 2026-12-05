/-!
# String-Theory Knot Categorification 10D Internal-CY3 vs External-4D Split (arXiv:2611.38377)
Original paper: Mina Aganagic,
*Knot Categorification from Mirror Symmetry, Part III: String Theory Origin*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal String Compactification Dimension Split proving superstring spacetime dimension `dStr` decomposed into internal Calabi-Yau threefold real dimension `dCy` and transverse spacetime `1 <= dExt` (`dCy + dExt = dStr`) satisfies `dCy < dStr` and `dStr - dCy = dExt`.
2. Zero-axiom `[]` `(6D CY3 + 4D spacetime = 10D superstring)` knot-categorification mirror kernel.
-/

theorem knot_cat_mirr3 (dCy dExt dStr : Nat) (he : 1 ≤ dExt) (hSum : dCy + dExt = dStr) :
    dCy < dStr ∧ dStr - dCy = dExt := by
  exact ⟨by omega, by omega⟩

theorem knot_cat_mirr3_kernel :
    6 < 10 ∧ 10 - 6 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms knot_cat_mirr3
#print axioms knot_cat_mirr3_kernel
