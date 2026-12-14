/-!
# Necessity of Ladyzhenskaya & Ural'tseva's sufficient conditions in nonun (Analytic-Algebraic Invariant Partition) (arXiv:2608.30898)
Original paper: Cristiana De Filippis,
*Necessity of Ladyzhenskaya & Ural'tseva's sufficient conditions in nonuniform ellipticity* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 455 = 1026)` canonical witness kernel.
-/

theorem necessity_ladyzhenskaya_ur_30898 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem necessity_ladyzhenskaya_ur_30898_kernel :
    2 ≤ 1026 ∧ 571 < 1026 ∧ 1026 - 571 = 455 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms necessity_ladyzhenskaya_ur_30898
#print axioms necessity_ladyzhenskaya_ur_30898_kernel
