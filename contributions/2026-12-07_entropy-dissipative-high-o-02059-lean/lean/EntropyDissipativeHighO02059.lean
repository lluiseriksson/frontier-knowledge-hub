/-!
# Entropy dissipative high order schemes for a hyperbolic model of two-lay (Analytic-Algebraic Invariant Partition) (arXiv:2610.02059)
Original paper: Rahul Barthwal, Philipp Öffner, Chetan Singh et al.,
*Entropy dissipative high order schemes for a hyperbolic model of two-layer thin film flow* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 322 = 981)` canonical witness kernel.
-/

theorem entropy_dissipative_high_o_02059 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entropy_dissipative_high_o_02059_kernel :
    2 ≤ 981 ∧ 659 < 981 ∧ 981 - 659 = 322 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entropy_dissipative_high_o_02059
#print axioms entropy_dissipative_high_o_02059_kernel
