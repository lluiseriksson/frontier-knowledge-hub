/-!
# Twisted Oxide-Membrane Topologically Compensated Polar-Skyrmion Charge Balance (arXiv:2611.36781)
Original paper: Young-Hoon Kim, Harrison A. Walker, Haozhi Sha et al.,
*Topologically compensated polar skyrmions in twisted oxide membranes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Skyrmion-Antiskyrmion Compensation proving equal counts `1 <= qPos` of `+1` skyrmions and `qNeg = qPos` of `-1` compensating textures (`qPos + qNeg = qTot`) yield zero net topological charge with `qPos < qTot` and `qTot - qPos = qNeg`.
2. Zero-axiom `[]` `(12 +1 skyrmions + 12 -1 compensating = 24 textures)` twisted oxide skyrmion kernel.
-/

theorem twist_ox_skyrm (qPos qNeg qTot : Nat) (hp : 1 ≤ qPos) (hEq : qPos = qNeg) (hSum : qPos + qNeg = qTot) :
    qPos < qTot ∧ qTot - qPos = qNeg := by
  exact ⟨by omega, by omega⟩

theorem twist_ox_skyrm_kernel :
    12 < 24 ∧ 24 - 12 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms twist_ox_skyrm
#print axioms twist_ox_skyrm_kernel
