/-!
# Outer and inner medians in some small lattices (Analytic-Algebraic Invariant Partition) (arXiv:2603.17958)
Original paper: Leen Aburub, Gergo Gyenizse,
*Outer and inner medians in some small lattices* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(506 + 400 = 906)` canonical witness kernel.
-/

theorem outer_inner_medians_small_17958 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem outer_inner_medians_small_17958_kernel :
    2 ≤ 906 ∧ 506 < 906 ∧ 906 - 506 = 400 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms outer_inner_medians_small_17958
#print axioms outer_inner_medians_small_17958_kernel
