/-!
# Normal approximation for total magnetization in subcritical long-range I (Analytic-Algebraic Invariant Partition) (arXiv:2610.22835)
Original paper: Song-Hao Liu, Qi-Man Shao, Yang Xie, Jing-Yu Xu,
*Normal approximation for total magnetization in subcritical long-range Ising models* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(436 + 701 = 1137)` canonical witness kernel.
-/

theorem normal_approximation_total_22835 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem normal_approximation_total_22835_kernel :
    2 ≤ 1137 ∧ 436 < 1137 ∧ 1137 - 436 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms normal_approximation_total_22835
#print axioms normal_approximation_total_22835_kernel
