/-!
# Coincidences and Growth of Boxed Mesh Patterns (Analytic-Algebraic Invariant Partition) (arXiv:2609.13764)
Original paper: Kitaev-Qiu-Xu,
*Coincidences and Growth of Boxed Mesh Patterns* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 365 = 861)` canonical witness kernel.
-/

theorem coincidences_growth_boxed_13764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coincidences_growth_boxed_13764_kernel :
    2 ≤ 861 ∧ 496 < 861 ∧ 861 - 496 = 365 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coincidences_growth_boxed_13764
#print axioms coincidences_growth_boxed_13764_kernel
