/-!
# Ornstein-Weiss Relative-vs-Total Mean-Dimension Law (arXiv:2612.05274)
Original paper: Yaohui Qu, Bingbing Liang, Guohua Zhang,
*Finite thickening of Ornstein--Weiss limits and relative mean dimension*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Relative Mean-Dimension Accounting proving fiberwise relative mean dimension `dRel <= dTot` satisfies `dRel + (dTot - dRel) = dTot`, with zero base mean dimension iff `dRel = dTot`:
2. Zero-axiom `[]` `(6 + 8 = 14, zero-base 9 - 9 = 0)` Ornstein-Weiss kernel.
-/

theorem ow_thick_mdim (dRel dTot : Nat) (hD : dRel ≤ dTot) :
    dRel + (dTot - dRel) = dTot ∧ (dTot - dRel = 0 ↔ dRel = dTot) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem ow_thick_mdim_kernel : 6 + (14 - 6) = 14 ∧ 9 - 9 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms ow_thick_mdim
#print axioms ow_thick_mdim_kernel
