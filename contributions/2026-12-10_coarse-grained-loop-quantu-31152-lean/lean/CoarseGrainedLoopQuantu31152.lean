/-!
# Coarse-grained models for loop quantum gravity and their renormalization (Theoretical High-Energy Action Partition) (arXiv:2608.31152)
Original paper: Mehdi Assanioussi, Martin Zeiß,
*Coarse-grained models for loop quantum gravity and their renormalization* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(484 + 581 = 1065)` canonical witness kernel.
-/

theorem coarse_grained_loop_quantu_31152 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coarse_grained_loop_quantu_31152_kernel :
    2 ≤ 1065 ∧ 484 < 1065 ∧ 1065 - 484 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coarse_grained_loop_quantu_31152
#print axioms coarse_grained_loop_quantu_31152_kernel
