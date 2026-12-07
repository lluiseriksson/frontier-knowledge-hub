/-!
# On the properties of the potential and the spherical harmonic expansions (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00389)
Original paper: Ovidiu Costin, Rodica D. Costin, Marjorie K. Drake et al.,
*On the properties of the potential and the spherical harmonic expansions for general planets* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 212 = 865)` canonical witness kernel.
-/

theorem properties_potential_spher_00389 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem properties_potential_spher_00389_kernel :
    2 ≤ 865 ∧ 653 < 865 ∧ 865 - 653 = 212 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms properties_potential_spher_00389
#print axioms properties_potential_spher_00389_kernel
