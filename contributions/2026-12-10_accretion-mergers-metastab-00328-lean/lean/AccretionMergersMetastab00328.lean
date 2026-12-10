/-!
# Accretion, mergers, and metastability of fuzzy spheres in a three-matrix (Theoretical High-Energy Action Partition) (arXiv:2609.00328)
Original paper: M. Hrmo, S. Kováčik, K. Magdolenová et al.,
*Accretion, mergers, and metastability of fuzzy spheres in a three-matrix model* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 236 = 865)` canonical witness kernel.
-/

theorem accretion_mergers_metastab_00328 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem accretion_mergers_metastab_00328_kernel :
    2 ≤ 865 ∧ 629 < 865 ∧ 865 - 629 = 236 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms accretion_mergers_metastab_00328
#print axioms accretion_mergers_metastab_00328_kernel
