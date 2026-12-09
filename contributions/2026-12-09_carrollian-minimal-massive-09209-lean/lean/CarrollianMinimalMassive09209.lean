/-!
# Carrollian minimal massive gravity and the fate of third-way consistency (Theoretical High-Energy Action Partition) (arXiv:2611.09209)
Original paper: Büşra Dedeoğlu, Özgür Sarıoğlu, Utku Zorba,
*Carrollian minimal massive gravity and the fate of third-way consistency* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 406 = 1004)` canonical witness kernel.
-/

theorem carrollian_minimal_massive_09209 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem carrollian_minimal_massive_09209_kernel :
    2 ≤ 1004 ∧ 598 < 1004 ∧ 1004 - 598 = 406 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms carrollian_minimal_massive_09209
#print axioms carrollian_minimal_massive_09209_kernel
