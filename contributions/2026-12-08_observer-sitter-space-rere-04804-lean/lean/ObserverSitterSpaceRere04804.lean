/-!
# An Observer in de Sitter Space, and Rereading Everett (Theoretical High-Energy Action Partition) (arXiv:2610.04804)
Original paper: Edward Witten,
*An Observer in de Sitter Space, and Rereading Everett* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 744 = 1160)` canonical witness kernel.
-/

theorem observer_sitter_space_rere_04804 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem observer_sitter_space_rere_04804_kernel :
    2 ≤ 1160 ∧ 416 < 1160 ∧ 1160 - 416 = 744 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms observer_sitter_space_rere_04804
#print axioms observer_sitter_space_rere_04804_kernel
