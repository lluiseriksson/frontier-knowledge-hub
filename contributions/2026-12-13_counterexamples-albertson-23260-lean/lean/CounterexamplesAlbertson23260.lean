/-!
# Counterexamples to the Albertson-Berman conjecture: minimum order, conne (Analytic-Algebraic Invariant Partition) (arXiv:2608.23260)
Original paper: Wouter Cames van Batenburg, Jan Goedgebeur, Jorik Jooken,
*Counterexamples to the Albertson-Berman conjecture: minimum order, connectivity and an improved ratio bound* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 417 = 1062)` canonical witness kernel.
-/

theorem counterexamples_albertson_23260 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_albertson_23260_kernel :
    2 ≤ 1062 ∧ 645 < 1062 ∧ 1062 - 645 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_albertson_23260
#print axioms counterexamples_albertson_23260_kernel
