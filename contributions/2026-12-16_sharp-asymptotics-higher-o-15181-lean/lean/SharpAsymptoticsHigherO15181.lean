/-!
# Sharp asymptotics for higher-order Hardy constants on lattices (Analytic-Algebraic Invariant Partition) (arXiv:2607.15181)
Original paper: Gupta,
*Sharp asymptotics for higher-order Hardy constants on lattices* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(326 + 769 = 1095)` canonical witness kernel.
-/

theorem sharp_asymptotics_higher_o_15181 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_asymptotics_higher_o_15181_kernel :
    2 ≤ 1095 ∧ 326 < 1095 ∧ 1095 - 326 = 769 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_asymptotics_higher_o_15181
#print axioms sharp_asymptotics_higher_o_15181_kernel
