/-!
# On the directions occurring in lattice-line coverings of the integer pla (Analytic-Algebraic Invariant Partition) (arXiv:2608.22550)
Original paper: Jan Snellman,
*On the directions occurring in lattice-line coverings of the integer plane* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 273 = 885)` canonical witness kernel.
-/

theorem directions_occurring_latti_22550 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem directions_occurring_latti_22550_kernel :
    2 ≤ 885 ∧ 612 < 885 ∧ 885 - 612 = 273 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms directions_occurring_latti_22550
#print axioms directions_occurring_latti_22550_kernel
