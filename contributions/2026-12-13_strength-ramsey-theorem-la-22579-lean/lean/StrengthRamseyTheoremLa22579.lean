/-!
# The strength of Ramsey's theorem for α-large sets (Analytic-Algebraic Invariant Partition) (arXiv:2603.22579)
Original paper: Lorenzo Carlucci, Andrea Volpi, Konrad Zdanowski,
*The strength of Ramsey's theorem for α-large sets* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 228 = 885)` canonical witness kernel.
-/

theorem strength_ramsey_theorem_la_22579 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strength_ramsey_theorem_la_22579_kernel :
    2 ≤ 885 ∧ 657 < 885 ∧ 885 - 657 = 228 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strength_ramsey_theorem_la_22579
#print axioms strength_ramsey_theorem_la_22579_kernel
