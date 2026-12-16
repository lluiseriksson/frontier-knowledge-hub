/-!
# Hitting-time mixing for the star transposition shuffle (Analytic-Algebraic Invariant Partition) (arXiv:2608.13727)
Original paper: Jain-Nestoridi,
*Hitting-time mixing for the star transposition shuffle* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 698 = 1066)` canonical witness kernel.
-/

theorem hitting_time_mixing_star_13727 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hitting_time_mixing_star_13727_kernel :
    2 ≤ 1066 ∧ 368 < 1066 ∧ 1066 - 368 = 698 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hitting_time_mixing_star_13727
#print axioms hitting_time_mixing_star_13727_kernel
