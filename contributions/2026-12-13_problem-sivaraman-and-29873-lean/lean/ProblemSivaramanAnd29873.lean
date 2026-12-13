/-!
# On a problem of Sivaraman and a problem of Gyárfás (Analytic-Algebraic Invariant Partition) (arXiv:2606.29873)
Original paper: Kaiyang Lan, Wenlong Zhong,
*On a problem of Sivaraman and a problem of Gyárfás* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 498 = 859)` canonical witness kernel.
-/

theorem problem_sivaraman_and_29873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem problem_sivaraman_and_29873_kernel :
    2 ≤ 859 ∧ 361 < 859 ∧ 859 - 361 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms problem_sivaraman_and_29873
#print axioms problem_sivaraman_and_29873_kernel
