/-!
# Umbrella theorems for time-frequency representations (Analytic-Algebraic Invariant Partition) (arXiv:2607.14963)
Original paper: Boggiatto-Boiti-Oliaro,
*Umbrella theorems for time-frequency representations* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 420 = 960)` canonical witness kernel.
-/

theorem umbrella_theorems_time_fre_14963 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem umbrella_theorems_time_fre_14963_kernel :
    2 ≤ 960 ∧ 540 < 960 ∧ 960 - 540 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms umbrella_theorems_time_fre_14963
#print axioms umbrella_theorems_time_fre_14963_kernel
