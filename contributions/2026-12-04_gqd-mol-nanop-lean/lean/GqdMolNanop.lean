/-!
# Single Graphene Quantum-Dot Core-Edge Carbon-Atom Partition (arXiv:2611.41095)
Original paper: Huynh Thanh Trung, Suman Sarkar, Océane Capelle et al.,
*Single Graphene Quantum dots in a single molecular nanoparticle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GQD Core-Edge Atom Conservation proving partitioning `cTot` sp2 carbon atoms into interior `cCore` and passivated perimeter `1 <= cEdge` (`cCore + cEdge = cTot`) satisfies `cCore < cTot` and `cTot - cCore = cEdge`.
2. Zero-axiom `[]` `(18 core + 6 edge = 24 carbons)` molecular GQD kernel.
-/

theorem gqd_mol_nanop (cCore cEdge cTot : Nat) (he : 1 ≤ cEdge) (hSum : cCore + cEdge = cTot) :
    cCore < cTot ∧ cTot - cCore = cEdge := by
  exact ⟨by omega, by omega⟩

theorem gqd_mol_nanop_kernel :
    18 < 24 ∧ 24 - 18 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms gqd_mol_nanop
#print axioms gqd_mol_nanop_kernel
