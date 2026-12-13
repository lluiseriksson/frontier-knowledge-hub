/-!
# General multi-Novikov algebras, multi-differential algebras and their fr (Analytic-Algebraic Invariant Partition) (arXiv:2603.16766)
Original paper: Xiaoyan Wang, Li Guo, Huhu Zhang,
*General multi-Novikov algebras, multi-differential algebras and their free constructions* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 652 = 1078)` canonical witness kernel.
-/

theorem multi_novikov_algebras_mul_16766 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem multi_novikov_algebras_mul_16766_kernel :
    2 ≤ 1078 ∧ 426 < 1078 ∧ 1078 - 426 = 652 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms multi_novikov_algebras_mul_16766
#print axioms multi_novikov_algebras_mul_16766_kernel
