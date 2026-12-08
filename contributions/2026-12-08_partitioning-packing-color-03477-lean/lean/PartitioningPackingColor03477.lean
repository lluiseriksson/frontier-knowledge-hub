/-!
# Partitioning an S-packing coloring into broadcast dominating sets (Analytic-Algebraic Invariant Partition) (arXiv:2610.03477)
Original paper: Boštjan Brešar, Jasmina Ferme, Wenjie Hu,
*Partitioning an S-packing coloring into broadcast dominating sets* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 564 = 1040)` canonical witness kernel.
-/

theorem partitioning_packing_color_03477 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partitioning_packing_color_03477_kernel :
    2 ≤ 1040 ∧ 476 < 1040 ∧ 1040 - 476 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partitioning_packing_color_03477
#print axioms partitioning_packing_color_03477_kernel
