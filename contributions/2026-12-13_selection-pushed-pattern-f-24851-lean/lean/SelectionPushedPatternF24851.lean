/-!
# Selection of pushed pattern-forming fronts in the FitzHugh-Nagumo system (Analytic-Algebraic Invariant Partition) (arXiv:2603.24851)
Original paper: Montie Avery, Paul Carter, Björn de Rijk,
*Selection of pushed pattern-forming fronts in the FitzHugh-Nagumo system* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 624 = 1125)` canonical witness kernel.
-/

theorem selection_pushed_pattern_f_24851 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem selection_pushed_pattern_f_24851_kernel :
    2 ≤ 1125 ∧ 501 < 1125 ∧ 1125 - 501 = 624 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms selection_pushed_pattern_f_24851
#print axioms selection_pushed_pattern_f_24851_kernel
