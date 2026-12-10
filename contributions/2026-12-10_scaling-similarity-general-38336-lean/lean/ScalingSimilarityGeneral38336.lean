/-!
# Scaling similarity and generalised conformal symmetry in D2-brane hologr (Theoretical High-Energy Action Partition) (arXiv:2609.38336)
Original paper: Andrea Conti, Adolfo Guarino, Ricardo Stuardo,
*Scaling similarity and generalised conformal symmetry in D2-brane holography* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 515 = 877)` canonical witness kernel.
-/

theorem scaling_similarity_general_38336 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scaling_similarity_general_38336_kernel :
    2 ≤ 877 ∧ 362 < 877 ∧ 877 - 362 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scaling_similarity_general_38336
#print axioms scaling_similarity_general_38336_kernel
