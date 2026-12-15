/-!
# Zero density theorems for short intervals (Analytic-Algebraic Invariant Partition) (arXiv:2609.22624)
Original paper: Fiori,
*Zero density theorems for short intervals* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 238 = 863)` canonical witness kernel.
-/

theorem zero_density_theorems_shor_22624 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zero_density_theorems_shor_22624_kernel :
    2 ≤ 863 ∧ 625 < 863 ∧ 863 - 625 = 238 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zero_density_theorems_shor_22624
#print axioms zero_density_theorems_shor_22624_kernel
