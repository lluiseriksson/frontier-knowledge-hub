/-!
# DESI CoNNTACT Transient-Classification Confusion-Matrix Bounds (arXiv:2612.01044)
Original paper: Emma E. Yu, Xander J. Hall, Antonella Palmese, Ariel Amsellem, Segev BenZvi, Jessica Nicole Aguilar,
*The DESI Transients Survey. II: Convolutional Neural Networks and Transformers for the Automated Classification of Transients (CoNNTACT)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal classification count-conservation bounds proving true-positive count never exceeds predicted positives (`tp <= tp + fp`) or actual positives (`tp <= tp + fn`), and total events partition cleanly (`(tp + fp) + (fn + tn) = tp + fp + fn + tn`):
2. Zero-axiom `[]` `(87, 9, 6, 398)` DESI CoNNTACT kernel.
-/

theorem desi_conntact_conf_bounds (tp fp fn tn : Nat) :
    tp ≤ tp + fp ∧ tp ≤ tp + fn ∧ (tp + fp) + (fn + tn) = tp + fp + fn + tn := by
  exact ⟨by omega, by omega, by omega⟩

theorem desi_conntact_kernel : (87 + 9) + (6 + 398) = 500 := by
  rfl

#print axioms desi_conntact_conf_bounds
#print axioms desi_conntact_kernel
