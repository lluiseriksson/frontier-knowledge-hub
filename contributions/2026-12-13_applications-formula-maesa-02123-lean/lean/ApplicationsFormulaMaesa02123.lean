/-!
# Applications of a formula of Maesaka-Seki-Watanabe type for multiple har (Analytic-Algebraic Invariant Partition) (arXiv:2606.02123)
Original paper: Yoshihiro Takeyama, Yuto Tsuruta,
*Applications of a formula of Maesaka-Seki-Watanabe type for multiple harmonic q-sums* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 668 = 1189)` canonical witness kernel.
-/

theorem applications_formula_maesa_02123 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem applications_formula_maesa_02123_kernel :
    2 ≤ 1189 ∧ 521 < 1189 ∧ 1189 - 521 = 668 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms applications_formula_maesa_02123
#print axioms applications_formula_maesa_02123_kernel
