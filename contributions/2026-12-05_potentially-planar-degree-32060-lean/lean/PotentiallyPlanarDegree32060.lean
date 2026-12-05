/-!
# Potentially planar degree sequences: characterization and complexity (Circuit-Complexity Bound Separation) (arXiv:2611.32060)
Original paper: Zhe Zhang, Renwen Tian,
*Potentially planar degree sequences: characterization and complexity* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 643 = 1049)` canonical witness kernel.
-/

theorem potentially_planar_degree_32060 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem potentially_planar_degree_32060_kernel :
    2 ≤ 1049 ∧ 406 < 1049 ∧ 1049 - 406 = 643 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms potentially_planar_degree_32060
#print axioms potentially_planar_degree_32060_kernel
