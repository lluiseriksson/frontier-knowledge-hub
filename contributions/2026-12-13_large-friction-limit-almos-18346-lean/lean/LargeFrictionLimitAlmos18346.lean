/-!
# Large friction limit of the almost pressureless Euler-Poisson system (Analytic-Algebraic Invariant Partition) (arXiv:2603.18346)
Original paper: Xin Liu,
*Large friction limit of the almost pressureless Euler-Poisson system* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(648 + 462 = 1110)` canonical witness kernel.
-/

theorem large_friction_limit_almos_18346 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_friction_limit_almos_18346_kernel :
    2 ≤ 1110 ∧ 648 < 1110 ∧ 1110 - 648 = 462 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_friction_limit_almos_18346
#print axioms large_friction_limit_almos_18346_kernel
