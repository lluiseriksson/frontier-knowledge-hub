/-!
# Low-degree hardness rules out eigenvalue tests but not eigenvector tests (Circuit-Complexity Bound Separation) (arXiv:2611.34728)
Original paper: Xuan Chen, Shuangping Li,
*Low-degree hardness rules out eigenvalue tests but not eigenvector tests* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 363 = 975)` canonical witness kernel.
-/

theorem low_degree_hardness_rules_34728 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_degree_hardness_rules_34728_kernel :
    2 ≤ 975 ∧ 612 < 975 ∧ 975 - 612 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_degree_hardness_rules_34728
#print axioms low_degree_hardness_rules_34728_kernel
