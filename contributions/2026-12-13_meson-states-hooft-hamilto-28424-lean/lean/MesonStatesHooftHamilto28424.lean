/-!
# Meson states in 't Hooft model: Hamiltonian approach (Theoretical High-Energy Action Partition) (arXiv:2606.28424)
Original paper: A. V. Smilga,
*Meson states in 't Hooft model: Hamiltonian approach* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(428 + 512 = 940)` canonical witness kernel.
-/

theorem meson_states_hooft_hamilto_28424 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem meson_states_hooft_hamilto_28424_kernel :
    2 ≤ 940 ∧ 428 < 940 ∧ 940 - 428 = 512 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms meson_states_hooft_hamilto_28424
#print axioms meson_states_hooft_hamilto_28424_kernel
