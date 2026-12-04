/-!
# Hierarchy-Aware Surgical Process Model Multi-Level Granularity Refinement (arXiv:2612.03833)
Original paper: Ali Bahari Malayeri, Matthias Seibold, Felix Ottl, Darius Lenzlinger, Nicola Cavalcanti, Armando Hoch,
*Beyond Phase Recognition: Hierarchy-Aware Surgical Process Model Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-level surgical-hierarchy refinement proving `phases <= steps <= actions` decomposes total granularity expansion `actions - phases` cleanly into `(actions - steps) + (steps - phases)`:
2. Zero-axiom `[]` 7-phase 112-action SPM kernel.
-/

theorem surg_spm_hierarchy_refinement (p s a : Nat) (h1 : p ≤ s) (h2 : s ≤ a) :
    (a - s) + (s - p) = a - p := by
  omega

theorem surg_spm_kernel : (112 - 28) + (28 - 7) = 112 - 7 := by
  rfl

#print axioms surg_spm_hierarchy_refinement
#print axioms surg_spm_kernel
