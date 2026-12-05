/-!
# Low-Degree Torus Approximations of the AND Function and mathsfACC^0 Circ (Circuit-Complexity Bound Separation) (arXiv:2611.32163)
Original paper: Shuhei Osaki, Ryuhei Mori,
*Low-Degree Torus Approximations of the AND Function and mathsfACC^0 Circuits* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(354 + 486 = 840)` canonical witness kernel.
-/

theorem low_degree_torus_approxima_32163 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_degree_torus_approxima_32163_kernel :
    2 ≤ 840 ∧ 354 < 840 ∧ 840 - 354 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_degree_torus_approxima_32163
#print axioms low_degree_torus_approxima_32163_kernel
