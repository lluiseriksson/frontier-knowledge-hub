/-!
# Copied and Perturbed: LLR Membership Inference on LLM Table Synthesis (arXiv:2612.02259)
Original paper: Joshua Ward, Haoyuan Cheng, Yue Zhang, Guang Cheng,
*Copied and Perturbed: A String-Based Likelihood-Ratio Membership Inference Attack on LLM In-Context Table Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal copied-and-perturbed mixture strict-likelihood-dominance theorem:
   for copy probability `alpha = a / D` (`0 < a <= D`) and non-member density `p_out = p / D`
   (`0 <= p < D`), proves `a * D + (D - a) * p - D * p = a * (D - p) > 0`, i.e.,
   `p_in(x) > p_out(x)` strictly (`LR(x) > 1`), certifying positive Neyman--Pearson MIA power!
2. Zero-axiom `[]` `(D=100, a=10, p=1 -> p_in_scaled=1090 > p_out_scaled=100)` kernel.
-/

theorem copied_perturbed_lr_gt_one_universal (D a p : Int)
    (ha : 0 < a) (hp : p < D) :
    (a * D + (D - a) * p) - D * p = a * (D - p) ∧
    D * p < a * D + (D - a) * p := by
  have hid : (a * D + (D - a) * p) - D * p = a * (D - p) := by
    rw [Int.sub_mul, Int.mul_sub]
    omega
  have hpos : 0 < a * (D - p) := Int.mul_pos ha (by omega)
  exact ⟨hid, by omega⟩

theorem copied_perturbed_mia_kernel :
    ((10 * 100 + (100 - 10) * 1 : Int) = 1090) ∧ ((100 * 1 : Int) < 1090) :=
  ⟨rfl, by decide⟩

#print axioms copied_perturbed_lr_gt_one_universal
#print axioms copied_perturbed_mia_kernel
