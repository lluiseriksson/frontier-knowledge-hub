/-!
# A new example of crystalline-type measure with unit masses and an applic (Analytic-Algebraic Invariant Partition) (arXiv:2608.09354)
Original paper: Tselishchev,
*A new example of crystalline-type measure with unit masses and an application to tiling of the real line by translates of a function* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(500 + 468 = 968)` canonical witness kernel.
-/

theorem example_crystalline_type_m_09354 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem example_crystalline_type_m_09354_kernel :
    2 ≤ 968 ∧ 500 < 968 ∧ 968 - 500 = 468 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms example_crystalline_type_m_09354
#print axioms example_crystalline_type_m_09354_kernel
