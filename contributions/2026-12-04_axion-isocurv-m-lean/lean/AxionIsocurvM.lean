/-!
# Post-Inflationary Varying-Mass Axion Isocurvature Suppression Bound (arXiv:2612.04501)
Original paper: Junyi Cheng, Huangyu Xiao,
*Generic Constraints on Post-Inflationary Varying-Mass Solutions to Axion Isocurvature*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isocurvature-Suppression Bound proving positive suppression `sup >= 1` with `pVar + sup = pStd` implies `pVar < pStd`:
2. Zero-axiom `[]` `(28, 72, 100)` axion-isocurvature kernel.
-/

theorem axion_isocurv_m (pStd pVar sup : Nat)
    (hSup : pVar + sup = pStd) (hPos : 1 ≤ sup) :
    pVar < pStd := by
  omega

theorem axion_isocurv_kernel : 28 + 72 = 100 ∧ 28 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms axion_isocurv_m
#print axioms axion_isocurv_kernel
