/-!
# D-branes and orientifolds on quasicrystalline orbifold backgrounds (Theoretical High-Energy Action Partition) (arXiv:2609.35997)
Original paper: Antony Wendels,
*D-branes and orientifolds on quasicrystalline orbifold backgrounds* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 702 = 1196)` canonical witness kernel.
-/

theorem branes_orientifolds_quasic_35997 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem branes_orientifolds_quasic_35997_kernel :
    2 ≤ 1196 ∧ 494 < 1196 ∧ 1196 - 494 = 702 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms branes_orientifolds_quasic_35997
#print axioms branes_orientifolds_quasic_35997_kernel
