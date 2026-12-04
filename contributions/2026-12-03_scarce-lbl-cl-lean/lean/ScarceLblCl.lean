/-!
# Scarce-Label Contrastive Pretraining Equal-Compute Allocation Conservation (arXiv:2612.02929)
Original paper: Mahmoud Alyosify, Mirna Imbabi, Natalie Nashed, Hazem M. Abbas,
*Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal equal-compute tradeoff conservation proving shifting `d <= cPre` compute from label-free pretraining into supervised fine-tuning preserves exact total compute (`(cPre - d) + (cFt + d) = cPre + cFt`):
2. Zero-axiom `[]` `(800, 200, 200)` equal-compute kernel.
-/

theorem scarce_lbl_equal_compute (cPre cFt d : Nat) (hd : d ≤ cPre) :
    (cPre - d) + (cFt + d) = cPre + cFt := by
  omega

theorem scarce_lbl_kernel : (800 - 200) + (200 + 200) = 800 + 200 := by
  rfl

#print axioms scarce_lbl_equal_compute
#print axioms scarce_lbl_kernel
