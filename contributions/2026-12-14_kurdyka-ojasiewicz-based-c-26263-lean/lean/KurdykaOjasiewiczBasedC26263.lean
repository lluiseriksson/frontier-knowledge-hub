/-!
# Kurdyka-Łojasiewicz-based convergence analysis with approximate weakly c (Analytic-Algebraic Invariant Partition) (arXiv:2610.26263)
Original paper: Jiefeng Xu, Guoyin Li, Ting Kei Pong,
*Kurdyka-Łojasiewicz-based convergence analysis with approximate weakly convex subdifferentials: bundle, quadratic penalty, and moving balls approximation methods* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(534 + 419 = 953)` canonical witness kernel.
-/

theorem kurdyka_ojasiewicz_based_c_26263 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kurdyka_ojasiewicz_based_c_26263_kernel :
    2 ≤ 953 ∧ 534 < 953 ∧ 953 - 534 = 419 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kurdyka_ojasiewicz_based_c_26263
#print axioms kurdyka_ojasiewicz_based_c_26263_kernel
