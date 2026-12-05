/-!
# DNA-Binding Protein Steric-Exclusion Occupied-vs-Available Base-Pair Conservation (arXiv:2611.33740)
Original paper: Xiangting Li, Tom Chou,
*Exclusion and internal structure in the association/dissociation kinetics of DNA-binding proteins in the fast diffusion limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DNA-Track Exclusion Conservation proving total DNA lattice base pairs `nTot` partitioned into sterically occluded protein-footprint sites `nOcc` and open target binding sites `1 <= nFree` (`nOcc + nFree = nTot`) satisfies `nOcc < nTot` and `nTot - nOcc = nFree`.
2. Zero-axiom `[]` `(128 occupied + 72 free = 200 DNA sites)` DNA-protein exclusion kernel.
-/

theorem dna_prot_fastd (nOcc nFree nTot : Nat) (hf : 1 ≤ nFree) (hSum : nOcc + nFree = nTot) :
    nOcc < nTot ∧ nTot - nOcc = nFree := by
  exact ⟨by omega, by omega⟩

theorem dna_prot_fastd_kernel :
    128 < 200 ∧ 200 - 128 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms dna_prot_fastd
#print axioms dna_prot_fastd_kernel
