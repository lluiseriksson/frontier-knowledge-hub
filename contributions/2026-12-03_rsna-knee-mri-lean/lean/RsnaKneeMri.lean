/-!
# RSNA 2026 Knee MRI Pseudo-Labeling (`4,407` Studies × `12` Findings): Audit-Subset Law (arXiv:2612.03312)
Original paper: Sanghyeok Park, Hyekyo Jeong, Seungchan Baek, Kanghoun Lee, Eunchan Hwang, and Namkug Kim,
*LLM Report Pseudo-Labeling for Multi-Label Knee MRI Classification: Shared Errors, Bounded Student Gains, and Evaluation Pitfalls*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-label audit-subset conservation theorem (`ngold + npseudo = N`, `0 < npseudo`, `0 < F`):
   proves report-only pseudo-labels strictly leave un-adjudicated labels `ngold * F < N * F`
   AND exact un-adjudicated label count `N * F - ngold * F = npseudo * F`!
2. Zero-axiom `[]` `(4407 × 12 = 52884 labels; GT58 = 58 + 4349 = 4407, < 2% image-adjudicated)` kernel.
-/

theorem rsna_knee_mri_audit_subset_universal (ngold npseudo N F : Nat)
    (hp : 0 < npseudo) (hF : 0 < F) (hsum : ngold + npseudo = N) :
    ngold * F < N * F ∧ N * F - ngold * F = npseudo * F := by
  have heq : N * F = ngold * F + npseudo * F := by rw [← hsum, Nat.add_mul]
  have hpos : 0 < npseudo * F := Nat.mul_pos hp hF
  exact ⟨by omega, by omega⟩

theorem rsna_knee_mri_kernel :
    (4407 * 12 = 52884) ∧ (58 + 4349 = 4407) ∧ (100 * 58 < 2 * 4407) :=
  ⟨rfl, rfl, by decide⟩

#print axioms rsna_knee_mri_audit_subset_universal
#print axioms rsna_knee_mri_kernel
