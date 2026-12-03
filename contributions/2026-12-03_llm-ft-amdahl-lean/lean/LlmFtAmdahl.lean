/-!
# End-to-End LLM Fine-Tuning Time: Amdahl's Law Serial Ceiling & Sublinear Scaling (arXiv:2612.02766)
Original paper: Breno Beleza, Felipe Lima, Isis Carvalho, Moises Dantas dos Santos, and Gabriel Pimenta de Freitas Cardoso,
*Predicting End-to-End Fine-Tuning Time for Generative Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Amdahl's-Law serial-ceiling & sublinear-GPU-scaling theorem:
   for serial fraction `s = a / D` (`0 < a < D`) and GPU count `P >= 2`, cleared speedup is
   `S(P) = (D * P) / (a * P + (D - a))`. Proves BOTH:
   - Strict serial ceiling `S(P) < D / a` (cleared: `(D * P) * a < D * (a * P + (D - a))`),
   - Strict sublinear speedup `S(P) < P` (cleared: `D * P < P * (a * P + (D - a))`)!
2. Zero-axiom `[]` `(10% serial overhead a=1, D=10, P=64 GPUs -> S(64) = 640/73 < 10 < 64)` kernel.
-/

theorem amdahl_llm_finetuning_ceiling_and_sublinear_universal (D a P : Nat)
    (ha0 : 0 < a) (haD : a < D) (hP : 2 ≤ P) :
    (D * P) * a < D * (a * P + (D - a)) ∧
    D * P < P * (a * P + (D - a)) := by
  have hceil : (D * P) * a < D * (a * P + (D - a)) := by
    rw [Nat.mul_add D (a * P) (D - a)]
    have h1 : (D * P) * a = D * (a * P) := by
      rw [Nat.mul_assoc D P a, Nat.mul_comm P a]
    have hpos : 0 < D * (D - a) := Nat.mul_pos (by omega) (by omega)
    omega
  have hsub : D * P < P * (a * P + (D - a)) := by
    have h1 : D < a * P + (D - a) := by
      have ha2 : 2 * a ≤ a * P := by
        rw [Nat.mul_comm a P]
        exact Nat.mul_le_mul_right a hP
      omega
    have h2 : P * D < P * (a * P + (D - a)) := Nat.mul_lt_mul_of_pos_left h1 (by omega)
    rw [Nat.mul_comm P D] at h2
    exact h2
  exact ⟨hceil, hsub⟩

theorem llm_ft_amdahl_kernel :
    ((10 * 64) * 1 < 10 * (1 * 64 + (10 - 1))) ∧ (10 * 64 < 64 * (1 * 64 + (10 - 1))) :=
  ⟨by decide, by decide⟩

#print axioms amdahl_llm_finetuning_ceiling_and_sublinear_universal
#print axioms llm_ft_amdahl_kernel
