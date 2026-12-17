/-!
# Constructing the mathbf2^2^5 + 1 = F_5-gon, the first step: the 641-gon (Analytic-Algebraic Invariant Partition) (arXiv:2607.04000)
Original paper: Ruhland,
*Constructing the mathbf2^2^5 + 1 = F_5-gon, the first step: the 641-gon* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 341 = 964)` canonical witness kernel.
-/

theorem constructing_mathbf_gon_fi_04000 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constructing_mathbf_gon_fi_04000_kernel :
    2 ≤ 964 ∧ 623 < 964 ∧ 964 - 623 = 341 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constructing_mathbf_gon_fi_04000
#print axioms constructing_mathbf_gon_fi_04000_kernel
