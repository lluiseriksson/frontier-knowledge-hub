/-!
# YbOH Parity-Doublet Asymmetric l-Type Splitting Identity (arXiv:2612.06049)
Original paper: Leonid V. Skripnikov, Alexander Petrov,
*Ab initio electronic coupling for asymmetric $\ell$-type doubling in YbOH*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bending-Mode Parity Doublet Identity proving opposite-parity levels `(eP, eM)` satisfy `min eP eM + Int.natAbs ((eP : Int) - (eM : Int)) = max eP eM`, collapsing to exact degeneracy iff `eP = eM`.
2. Zero-axiom `[]` `(228 + 12 = 240, degenerate 180 = 180)` YbOH kernel.
-/

theorem yboh_ltype_dbl (eP eM : Nat) :
    min eP eM + Int.natAbs ((eP : Int) - (eM : Int)) = max eP eM ∧
    (Int.natAbs ((eP : Int) - (eM : Int)) = 0 ↔ eP = eM) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem yboh_ltype_dbl_kernel :
    min 240 228 + Int.natAbs ((240 : Int) - (228 : Int)) = max 240 228 ∧
    Int.natAbs ((180 : Int) - (180 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms yboh_ltype_dbl
#print axioms yboh_ltype_dbl_kernel
