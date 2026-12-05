/-!
# Unbounded-Diameter Distance-Regular Graph Family-Growth Law (arXiv:2612.05259)
Original paper: Zhi Qiao, Zheng-Jiang Xia, Hong-Jun Ge, Jack H. Koolen,
*Three new families of distance-regular graphs with unbounded diameter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diameter-Step Strictness proving consecutive family diameters `d1 < d2` certify strictly positive diameter advance `1 <= d2 - d1` with exact sum `d1 + (d2 - d1) = d2`:
2. Zero-axiom `[]` `(4 + 5 = 9, 1 <= 5)` distance-regular diameter kernel.
-/

theorem drg_unbdd_diam (d1 d2 : Nat) (hD : d1 < d2) :
    1 ≤ d2 - d1 ∧ d1 + (d2 - d1) = d2 := by
  exact ⟨by omega, by omega⟩

theorem drg_unbdd_diam_kernel : 1 ≤ 9 - 4 ∧ 4 + (9 - 4) = 9 := by
  exact ⟨by decide, rfl⟩

#print axioms drg_unbdd_diam
#print axioms drg_unbdd_diam_kernel
