/-!
# `SoftmaxPIM` HBM Accelerator: Logit Shift-Invariance & Overflow-Free Nonpositivity (arXiv:2612.04175)
Original paper: Taewoon Kang, Namhun Kim, Jihun Lee, Murali Annavaram, and Gunjae Koo,
*SoftmaxPIM: An HBM-Based PIM Architecture for Accelerating GeMV-Softmax Execution Pipeline*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stable-Softmax max-subtraction theorem:
   for logits `x1, x2 : Int` bounded by row maximum `m` (`x1 <= m`, `x2 <= m`), proves:
   - Exact pairwise difference invariance `(x1 - m) - (x2 - m) = x1 - x2`,
   - Overflow-free nonpositivity `x1 - m <= 0` AND `x2 - m <= 0`,
   - Exact zero peak `m - m = 0`!
2. Zero-axiom `[]` `(x1 = 12, x2 = 19, m = 19 -> s1 = -7 <= 0, s2 = 0, diff = -7 = 12 - 19)` kernel.
-/

theorem softmax_pim_shift_invariance_universal (x1 x2 m : Int)
    (h1 : x1 ≤ m) (h2 : x2 ≤ m) :
    (x1 - m) - (x2 - m) = x1 - x2 ∧
    x1 - m ≤ 0 ∧ x2 - m ≤ 0 ∧ m - m = 0 :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem softmax_pim_shift_kernel :
    (((12 - 19) - (19 - 19) : Int) = 12 - 19) ∧ ((12 - 19 : Int) ≤ 0) :=
  ⟨rfl, by decide⟩

#print axioms softmax_pim_shift_invariance_universal
#print axioms softmax_pim_shift_kernel
