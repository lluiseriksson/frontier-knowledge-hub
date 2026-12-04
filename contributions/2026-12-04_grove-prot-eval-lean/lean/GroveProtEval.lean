/-!
# GROVE Function-Conditioned Protein Design Specificity-vs-Overlap Decomposition (arXiv:2612.05134)
Original paper: Leandro Yu Jin Liang, Bin Feng, Zi-Ang Ma, Jingyu Liu, Ming Zhang,
*GROVE: Rethinking Evaluation of Function-Conditioned Protein Design -- Target Specificity or Reference Overlap?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Design-Specificity Decomposition proving that partitioning functional protein hits `nHit = nRefOv + nNovSpec` inside `nHit + nMiss = nTot` satisfies `nRefOv + nNovSpec + nMiss = nTot ∧ nNovSpec <= nHit`:
2. Zero-axiom `[]` `(100, 60, 40, 25, 35)` GROVE protein-evaluation kernel.
-/

theorem grove_prot_eval (nHit nMiss nTot nRefOv nNovSpec : Nat)
    (hH : nHit + nMiss = nTot) (hS : nRefOv + nNovSpec = nHit) :
    nRefOv + nNovSpec + nMiss = nTot ∧ nNovSpec ≤ nHit := by
  exact ⟨by omega, by omega⟩

theorem grove_prot_kernel : 25 + 35 + 40 = 100 ∧ 35 ≤ 60 := by
  exact ⟨rfl, by decide⟩

#print axioms grove_prot_eval
#print axioms grove_prot_kernel
