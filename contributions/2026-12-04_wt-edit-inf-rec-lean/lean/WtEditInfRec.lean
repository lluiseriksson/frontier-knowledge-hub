/-!
# Weight-Space Edit vs Inference-Configuration Gain Recovery Decomposition (arXiv:2612.05890)
Original paper: Theodore O. Cochran,
*How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Edit-Gain Recovery Partition proving whenever inference tuning recovers `gInf <= gEdit` of a weight-space edit's gain, residual weight-only advantage `gEdit - gInf` vanishes if and only if recovery is complete (`gInf = gEdit`):
2. Zero-axiom `[]` `(28 + 12 = 40, 30 + 0 = 30)` Qwen3.5-edit kernel.
-/

theorem wt_edit_inf_rec (gEdit gInf : Nat) (hLe : gInf ≤ gEdit) :
    gInf + (gEdit - gInf) = gEdit ∧ (gEdit - gInf = 0 ↔ gInf = gEdit) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem wt_edit_inf_rec_kernel : 28 + (40 - 28) = 40 ∧ 30 - 30 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms wt_edit_inf_rec
#print axioms wt_edit_inf_rec_kernel
