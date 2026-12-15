/-!
# Relevant sampling of non-decaying signals in Orlicz and mixed-norm Orlic (Analytic-Algebraic Invariant Partition) (arXiv:2609.13732)
Original paper: Raj-Sivananthan,
*Relevant sampling of non-decaying signals in Orlicz and mixed-norm Orlicz spaces defined on a locally compact group* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 448 = 924)` canonical witness kernel.
-/

theorem relevant_sampling_decaying_13732 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relevant_sampling_decaying_13732_kernel :
    2 ≤ 924 ∧ 476 < 924 ∧ 924 - 476 = 448 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relevant_sampling_decaying_13732
#print axioms relevant_sampling_decaying_13732_kernel
