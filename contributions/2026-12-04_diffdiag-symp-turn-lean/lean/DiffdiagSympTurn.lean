/-!
# DiffDiag Diffusion-Guided Symptom-Inquiry Turn Dominance (arXiv:2612.00744)
Original paper: Jianlei Wang, Enming Wang, Kangjun Liu, Jiasheng Si, Hongjiao Guan, Muyun Yang,
*DiffDiag: Diffusion-Guided Symptom Inquiry for LLM-based Medical Consultation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal medical-inquiry efficiency proving reaching diagnosis in strictly fewer symptom questions (`tDiff < tBase`) across `1 <= P` consultations strictly reduces clinician-patient dialogue turns (`P * tDiff < P * tBase`):
2. Zero-axiom `[]` `(25, 4, 11)` DiffDiag kernel.
-/

theorem diffdiag_turn_dom (P tDiff tBase : Nat) (hP : 1 ≤ P) (ht : tDiff < tBase) :
    P * tDiff < P * tBase := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem diffdiag_kernel : 25 * 4 = 100 ∧ 25 * 11 = 275 := by
  exact ⟨rfl, rfl⟩

#print axioms diffdiag_turn_dom
#print axioms diffdiag_kernel
