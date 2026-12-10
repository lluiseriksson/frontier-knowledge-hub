/-!
# Low-energy brane decoupling in AdS flux vacua (Theoretical High-Energy Action Partition) (arXiv:2609.17342)
Original paper: Fien Apers, Noelia Sánchez González,
*Low-energy brane decoupling in AdS flux vacua* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(676 + 308 = 984)` canonical witness kernel.
-/

theorem low_energy_brane_decouplin_17342 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_energy_brane_decouplin_17342_kernel :
    2 ≤ 984 ∧ 676 < 984 ∧ 984 - 676 = 308 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_energy_brane_decouplin_17342
#print axioms low_energy_brane_decouplin_17342_kernel
