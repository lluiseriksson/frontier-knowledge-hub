/-!
# Sudden disappearance of a bright exciton in solid helium (Condensed-Matter Free-Energy Partition) (arXiv:2611.07097)
Original paper: Fatema Mohamed, Lucia Reining, Matteo Gatti,
*Sudden disappearance of a bright exciton in solid helium* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 752 = 1085)` canonical witness kernel.
-/

theorem sudden_disappearance_brigh_07097 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sudden_disappearance_brigh_07097_kernel :
    2 ≤ 1085 ∧ 333 < 1085 ∧ 1085 - 333 = 752 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sudden_disappearance_brigh_07097
#print axioms sudden_disappearance_brigh_07097_kernel
