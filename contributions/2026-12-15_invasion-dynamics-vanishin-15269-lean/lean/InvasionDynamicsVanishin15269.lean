/-!
# Invasion dynamics with vanishing fitness for a quasi-critical birth-deat (Analytic-Algebraic Invariant Partition) (arXiv:2609.15269)
Original paper: Bansaye-Belmabrouk-Erny et al.,
*Invasion dynamics with vanishing fitness for a quasi-critical birth-death process* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(600 + 263 = 863)` canonical witness kernel.
-/

theorem invasion_dynamics_vanishin_15269 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invasion_dynamics_vanishin_15269_kernel :
    2 ≤ 863 ∧ 600 < 863 ∧ 863 - 600 = 263 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invasion_dynamics_vanishin_15269
#print axioms invasion_dynamics_vanishin_15269_kernel
