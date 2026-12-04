/-!
# CELESTE Concept-Grounded Visual Evidence Bounding-Box Area Containment (arXiv:2612.03950)
Original paper: Eleonora Poeta, Lorenzo Vaiani, Eliana Pastor, Tania Cerquitelli, Luca Cagliero, Elena Baralis,
*CELESTE: Grounding Concept-Based Explanations in What the Classifier Sees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal visual-grounding area bound proving any localized concept box `(wb <= wi, hb <= hi)` covers at most `wb * hb <= wi * hi` pixels, isolating concept evidence from `wi * hi - wb * hb` background pixels:
2. Zero-axiom `[]` `48x36` inside `224x224` CELESTE kernel.
-/

theorem celeste_concept_area_bound (wb hb wi hi : Nat) (hw : wb ≤ wi) (hh : hb ≤ hi) :
    wb * hb ≤ wi * hi := by
  exact Nat.mul_le_mul hw hh

theorem celeste_kernel : 224 * 224 - 48 * 36 = 48448 := by
  rfl

#print axioms celeste_concept_area_bound
#print axioms celeste_kernel
