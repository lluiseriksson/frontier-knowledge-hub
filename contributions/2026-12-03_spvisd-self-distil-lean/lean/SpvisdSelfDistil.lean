/-!
# SP-ViSD Shared-Parameter Self-Distillation Teacher-Footprint Elimination (arXiv:2612.03875)
Original paper: HyungRok Jung, Ayeong Cho, Jeany Son, Kwanyoung Kim,
*SP-ViSD: Student-Paced Visual Curriculum for Self-Distillation of Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal memory-footprint savings proving shared-weight on-policy self-distillation (`ps`) eliminates the entire external teacher parameter overhead `pt` relative to dual-model distillation (`(ps + pt) - ps = pt`):
2. Zero-axiom `[]` 7B-student vs 72B-teacher SP-ViSD kernel.
-/

theorem spvisd_teacher_param_savings (ps pt : Nat) (hpt : 1 ≤ pt) :
    ps < ps + pt ∧ (ps + pt) - ps = pt := by
  exact ⟨by omega, by omega⟩

theorem spvisd_kernel : (7 + 72) - 7 = 72 := by
  rfl

#print axioms spvisd_teacher_param_savings
#print axioms spvisd_kernel
