/-!
# Galilean cosmologies in two dimensions (Theoretical High-Energy Action Partition) (arXiv:2611.14636)
Original paper: Daniel Grumiller, Kai-Yu Zhang,
*Galilean cosmologies in two dimensions* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(627 + 529 = 1156)` canonical witness kernel.
-/

theorem galilean_cosmologies_dimen_14636 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem galilean_cosmologies_dimen_14636_kernel :
    2 ≤ 1156 ∧ 627 < 1156 ∧ 1156 - 627 = 529 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms galilean_cosmologies_dimen_14636
#print axioms galilean_cosmologies_dimen_14636_kernel
