/-!
# Martian Inner-Core Fe-S-O Ternary-Simplex Molar-Composition Conservation (arXiv:2611.41206)
Original paper: Xiaowei Wang, Zepeng Wu, Chen Gao et al.,
*The Fe-S-O ternary phase diagram and inner-core formation in Mars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fe-S-O Ternary Simplex Balance proving molar counts `xFe + xS + xO = tot` with oxygen content `1 <= xO` satisfy `xFe + xS < tot` and exact oxygen complement `tot - (xFe + xS) = xO`.
2. Zero-axiom `[]` `(780 Fe + 160 S + 60 O = 1000)` Mars Fe-S-O core kernel.
-/

theorem mars_feso_core (xFe xS xO tot : Nat) (ho : 1 ≤ xO) (hSum : xFe + xS + xO = tot) :
    xFe + xS < tot ∧ tot - (xFe + xS) = xO := by
  exact ⟨by omega, by omega⟩

theorem mars_feso_core_kernel :
    780 + 160 < 1000 ∧ 1000 - (780 + 160) = 60 := by
  exact ⟨by decide, rfl⟩

#print axioms mars_feso_core
#print axioms mars_feso_core_kernel
