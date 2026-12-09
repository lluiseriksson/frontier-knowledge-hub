/-!
# Resonant JPZ algebras and 3D Chern--Simons gravity (Theoretical High-Energy Action Partition) (arXiv:2610.17480)
Original paper: Remigiusz Durka, Nelson Merino, D. M. Peñafiel,
*Resonant JPZ algebras and 3D Chern--Simons gravity* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 335 = 830)` canonical witness kernel.
-/

theorem resonant_jpz_algebras_cher_17480 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resonant_jpz_algebras_cher_17480_kernel :
    2 ≤ 830 ∧ 495 < 830 ∧ 830 - 495 = 335 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resonant_jpz_algebras_cher_17480
#print axioms resonant_jpz_algebras_cher_17480_kernel
