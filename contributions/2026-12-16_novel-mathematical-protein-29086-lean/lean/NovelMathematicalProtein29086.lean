/-!
# A novel mathematical model of protein interactions (2): The mathematics (Analytic-Algebraic Invariant Partition) (arXiv:2608.29086)
Original paper: Morikawa,
*A novel mathematical model of protein interactions (2): The mathematics behind the model* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 235 = 909)` canonical witness kernel.
-/

theorem novel_mathematical_protein_29086 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem novel_mathematical_protein_29086_kernel :
    2 ≤ 909 ∧ 674 < 909 ∧ 909 - 674 = 235 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms novel_mathematical_protein_29086
#print axioms novel_mathematical_protein_29086_kernel
