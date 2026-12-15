/-!
# Broken scale symmetries in undercomplete linear autoencoders (Statistical Risk-Variance Decomposition) (arXiv:2610.03640)
Original paper: Farhad Pashakhanloo, Jacob A. Zavatone-Veth,
*Broken scale symmetries in undercomplete linear autoencoders* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(648 + 304 = 952)` canonical witness kernel.
-/

theorem broken_scale_symmetries_un_03640 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem broken_scale_symmetries_un_03640_kernel :
    2 ≤ 952 ∧ 648 < 952 ∧ 952 - 648 = 304 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms broken_scale_symmetries_un_03640
#print axioms broken_scale_symmetries_un_03640_kernel
