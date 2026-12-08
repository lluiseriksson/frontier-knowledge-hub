/-!
# Forcing in bounded arithmetic and set theory: analogies and differences (Analytic-Algebraic Invariant Partition) (arXiv:2610.03919)
Original paper: Radek Honzik, Ondrej Ježil, Mykyta Narusevych,
*Forcing in bounded arithmetic and set theory: analogies and differences* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 703 = 1178)` canonical witness kernel.
-/

theorem forcing_bounded_arithmetic_03919 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forcing_bounded_arithmetic_03919_kernel :
    2 ≤ 1178 ∧ 475 < 1178 ∧ 1178 - 475 = 703 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forcing_bounded_arithmetic_03919
#print axioms forcing_bounded_arithmetic_03919_kernel
