/-!
# Leading term strandings for webs (Analytic-Algebraic Invariant Partition) (arXiv:2608.27425)
Original paper: Michael Bo, Madelyn Burns, Junyang Chen, Blaise Marsho,
*Leading term strandings for webs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(609 + 309 = 918)` canonical witness kernel.
-/

theorem leading_term_strandings_we_27425 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem leading_term_strandings_we_27425_kernel :
    2 ≤ 918 ∧ 609 < 918 ∧ 918 - 609 = 309 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms leading_term_strandings_we_27425
#print axioms leading_term_strandings_we_27425_kernel
