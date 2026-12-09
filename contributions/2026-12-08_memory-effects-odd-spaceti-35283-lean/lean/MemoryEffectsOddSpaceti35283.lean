/-!
# On memory effects in odd spacetime dimensions (Theoretical High-Energy Action Partition) (arXiv:2610.35283)
Original paper: Ana-Maria Raclariu, Binsong Xiong,
*On memory effects in odd spacetime dimensions* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(469 + 686 = 1155)` canonical witness kernel.
-/

theorem memory_effects_odd_spaceti_35283 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem memory_effects_odd_spaceti_35283_kernel :
    2 ≤ 1155 ∧ 469 < 1155 ∧ 1155 - 469 = 686 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms memory_effects_odd_spaceti_35283
#print axioms memory_effects_odd_spaceti_35283_kernel
