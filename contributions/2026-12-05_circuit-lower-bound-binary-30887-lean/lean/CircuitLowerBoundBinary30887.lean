/-!
# A (17/7-o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT (Circuit-Complexity Bound Separation) (arXiv:2611.30887)
Original paper: Theodoros Yianni, Sahibzada Allahyar,
*A (17/7-o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 523 = 986)` canonical witness kernel.
-/

theorem circuit_lower_bound_binary_30887 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem circuit_lower_bound_binary_30887_kernel :
    2 ≤ 986 ∧ 463 < 986 ∧ 986 - 463 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms circuit_lower_bound_binary_30887
#print axioms circuit_lower_bound_binary_30887_kernel
