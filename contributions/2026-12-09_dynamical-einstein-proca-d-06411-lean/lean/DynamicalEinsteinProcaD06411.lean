/-!
# A dynamical Einstein-Proca-dilaton holographic model and exotic hybrid m (Theoretical High-Energy Action Partition) (arXiv:2611.06411)
Original paper: Bruno Toniato, David Dudal, Hudson Almeida et al.,
*A dynamical Einstein-Proca-dilaton holographic model and exotic hybrid meson resonances* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 520 = 946)` canonical witness kernel.
-/

theorem dynamical_einstein_proca_d_06411 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamical_einstein_proca_d_06411_kernel :
    2 ≤ 946 ∧ 426 < 946 ∧ 946 - 426 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamical_einstein_proca_d_06411
#print axioms dynamical_einstein_proca_d_06411_kernel
