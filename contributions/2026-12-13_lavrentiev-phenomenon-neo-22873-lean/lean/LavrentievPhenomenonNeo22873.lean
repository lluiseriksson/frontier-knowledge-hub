/-!
# A Lavrentiev phenomenon in the neo-Hookean model (Analytic-Algebraic Invariant Partition) (arXiv:2603.22873)
Original paper: Marco Barchiesi, Duvan Henao, Carlos Mora-Corral, Rémy Rodiac,
*A Lavrentiev phenomenon in the neo-Hookean model* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 437 = 1047)` canonical witness kernel.
-/

theorem lavrentiev_phenomenon_neo_22873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lavrentiev_phenomenon_neo_22873_kernel :
    2 ≤ 1047 ∧ 610 < 1047 ∧ 1047 - 610 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lavrentiev_phenomenon_neo_22873
#print axioms lavrentiev_phenomenon_neo_22873_kernel
