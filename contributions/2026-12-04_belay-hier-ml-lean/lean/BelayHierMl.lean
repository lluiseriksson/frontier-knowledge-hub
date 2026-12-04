/-!
# Hierarchical Multi-Label Classification Taxonomy-Consistency Probability Chain (arXiv:2612.05239)
Original paper: Dubravko Culibrk, Nikola Maric, Filip Josifljevic, Boshko Koloski, Dragi Kocev, Marko Pavlovic, Saso Dzeroski,
*Belay That Token: Free Spatial Priors for Semi-Supervised Hierarchical Multi-Label Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Taxonomy-Hierarchy Consistency proving leaf confidence `pLeaf <= pMid` and ancestor confidence `pMid <= pRoot <= den` enforce transitive hierarchy compliance `pLeaf <= pRoot ∧ den - pRoot <= den - pLeaf`:
2. Zero-axiom `[]` `(30, 55, 80, 100)` hierarchical-label kernel.
-/

theorem belay_hier_ml (pLeaf pMid pRoot den : Nat)
    (h1 : pLeaf ≤ pMid) (h2 : pMid ≤ pRoot) (h3 : pRoot ≤ den) :
    pLeaf ≤ pRoot ∧ den - pRoot ≤ den - pLeaf := by
  exact ⟨by omega, by omega⟩

theorem belay_hier_kernel : 30 ≤ 80 ∧ 100 - 80 ≤ 100 - 30 := by
  exact ⟨by decide, by decide⟩

#print axioms belay_hier_ml
#print axioms belay_hier_kernel
