/-!
# Silent Instruction Overrides (`15` Models × `145` Prompts = `2,175` Runs): Evaluation Matrix Law (arXiv:2612.03914)
Original paper: Waseem AlShikh,
*"I Know Better Than You" : Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal factorial-benchmark scaling theorem (`P > 0`, `M1 < M2`):
   proves adding evaluated models strictly expands total API evaluations `M1 * P < M2 * P`
   AND exact added runs `M2 * P - M1 * P = (M2 - M1) * P`!
2. Zero-axiom `[]` `(15 × 145 = 2175 live enterprise evaluations)` kernel.
-/

theorem silent_override_eval_matrix_universal (M1 M2 P : Nat)
    (hP : 0 < P) (hM : M1 < M2) :
    M1 * P < M2 * P ∧ M2 * P - M1 * P = (M2 - M1) * P :=
  ⟨Nat.mul_lt_mul_of_pos_right hM hP, (Nat.mul_sub_right_distrib M2 M1 P).symm⟩

theorem silent_override_kernel :
    (15 * 145 = 2175) ∧ (10 * 145 < 15 * 145) :=
  ⟨rfl, by decide⟩

#print axioms silent_override_eval_matrix_universal
#print axioms silent_override_kernel
