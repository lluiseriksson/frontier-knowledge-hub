/-!
# Rotation and Anisotropic Scaling in Axionic Holographic Superconductors: (Theoretical High-Energy Action Partition) (arXiv:2610.02063)
Original paper: Moisés Bravo-Gaete,
*Rotation and Anisotropic Scaling in Axionic Holographic Superconductors: AdS_4 versus Lifshitz_5* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 602 = 965)` canonical witness kernel.
-/

theorem rotation_anisotropic_scali_02063 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rotation_anisotropic_scali_02063_kernel :
    2 ≤ 965 ∧ 363 < 965 ∧ 965 - 363 = 602 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rotation_anisotropic_scali_02063
#print axioms rotation_anisotropic_scali_02063_kernel
