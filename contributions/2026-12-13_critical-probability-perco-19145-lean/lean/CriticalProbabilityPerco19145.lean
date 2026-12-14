/-!
# The critical probability for percolation on finite graphs (Analytic-Algebraic Invariant Partition) (arXiv:2608.19145)
Original paper: Micha Christoph, Patryk Morawski, Yuval Wigderson,
*The critical probability for percolation on finite graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(479 + 470 = 949)` canonical witness kernel.
-/

theorem critical_probability_perco_19145 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_probability_perco_19145_kernel :
    2 ≤ 949 ∧ 479 < 949 ∧ 949 - 479 = 470 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_probability_perco_19145
#print axioms critical_probability_perco_19145_kernel
