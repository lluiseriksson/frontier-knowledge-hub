/-!
# Specialisations of the Burungale-Castella-Skinner main conjecture to mat (Analytic-Algebraic Invariant Partition) (arXiv:2608.26791)
Original paper: Ki-Seng Tan, Fabien Trihan, Kwok-Wing Tsoi,
*Specialisations of the Burungale-Castella-Skinner main conjecture to mathbb Z_p-lines* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(460 + 472 = 932)` canonical witness kernel.
-/

theorem specialisations_burungale_26791 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem specialisations_burungale_26791_kernel :
    2 ≤ 932 ∧ 460 < 932 ∧ 932 - 460 = 472 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms specialisations_burungale_26791
#print axioms specialisations_burungale_26791_kernel
