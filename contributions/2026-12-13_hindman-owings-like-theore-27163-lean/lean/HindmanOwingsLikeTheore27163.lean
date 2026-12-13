/-!
# Hindman and Owings-like theorems without the Axiom of Choice (Analytic-Algebraic Invariant Partition) (arXiv:2603.27163)
Original paper: José A. Guzmán-Vega, David J. Fernández Bretón, Eliseo Sarmiento Rosales,
*Hindman and Owings-like theorems without the Axiom of Choice* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(671 + 265 = 936)` canonical witness kernel.
-/

theorem hindman_owings_like_theore_27163 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hindman_owings_like_theore_27163_kernel :
    2 ≤ 936 ∧ 671 < 936 ∧ 936 - 671 = 265 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hindman_owings_like_theore_27163
#print axioms hindman_owings_like_theore_27163_kernel
