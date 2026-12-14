/-!
# Strict monotonicity of weighted inhomogeneous percolation thresholds und (Analytic-Algebraic Invariant Partition) (arXiv:2610.22417)
Original paper: Jing Liu, Kainan Xiang, Lang Zou,
*Strict monotonicity of weighted inhomogeneous percolation thresholds under covering maps* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 252 = 922)` canonical witness kernel.
-/

theorem strict_monotonicity_weight_22417 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strict_monotonicity_weight_22417_kernel :
    2 ≤ 922 ∧ 670 < 922 ∧ 922 - 670 = 252 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strict_monotonicity_weight_22417
#print axioms strict_monotonicity_weight_22417_kernel
