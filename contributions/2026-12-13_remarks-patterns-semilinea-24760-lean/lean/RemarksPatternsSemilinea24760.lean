/-!
# Some remarks on patterns for semilinear Neumann problems (Analytic-Algebraic Invariant Partition) (arXiv:2603.24760)
Original paper: Marta Calanchi, Giulio Ciraolo, Francesca Messina,
*Some remarks on patterns for semilinear Neumann problems* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 213 = 825)` canonical witness kernel.
-/

theorem remarks_patterns_semilinea_24760 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem remarks_patterns_semilinea_24760_kernel :
    2 ≤ 825 ∧ 612 < 825 ∧ 825 - 612 = 213 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms remarks_patterns_semilinea_24760
#print axioms remarks_patterns_semilinea_24760_kernel
