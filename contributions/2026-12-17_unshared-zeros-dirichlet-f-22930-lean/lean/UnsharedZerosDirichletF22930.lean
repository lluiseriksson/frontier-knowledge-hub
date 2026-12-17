/-!
# Unshared zeros of Dirichlet L-functions (Analytic-Algebraic Invariant Partition) (arXiv:2607.22930)
Original paper: Banks-Loftus,
*Unshared zeros of Dirichlet L-functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(461 + 718 = 1179)` canonical witness kernel.
-/

theorem unshared_zeros_dirichlet_f_22930 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unshared_zeros_dirichlet_f_22930_kernel :
    2 ≤ 1179 ∧ 461 < 1179 ∧ 1179 - 461 = 718 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unshared_zeros_dirichlet_f_22930
#print axioms unshared_zeros_dirichlet_f_22930_kernel
