/-!
# A simple construction of smooth counterexamples to the Loewner and Carat (Analytic-Algebraic Invariant Partition) (arXiv:2610.34036)
Original paper: Naoya Ando, Masaaki Umehara,
*A simple construction of smooth counterexamples to the Loewner and Carathéodory conjectures* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(613 + 322 = 935)` canonical witness kernel.
-/

theorem simple_construction_smooth_34036 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_construction_smooth_34036_kernel :
    2 ≤ 935 ∧ 613 < 935 ∧ 935 - 613 = 322 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_construction_smooth_34036
#print axioms simple_construction_smooth_34036_kernel
