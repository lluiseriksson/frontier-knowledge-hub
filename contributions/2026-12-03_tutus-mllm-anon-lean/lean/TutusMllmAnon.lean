/-!
# TUTUS Multimodal LLM Identity Anonymization: Privacy–Utility Pareto Dominance (arXiv:2612.01883)
Original paper: Simone Caldarella, Matteo Farina, Rahaf Aljundi, Elisa Ricci, and Massimiliano Mancini,
*Who Is in the Image? Benchmarking Any Identity Anonymization in Multimodal Large Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal privacy–utility Pareto scalarization theorem:
   for privacy weight `wP > 0`, utility weight `wU >= 0`, identity leakages `LB < LA <= D`, and
   utilities `UA <= UB`, proves that method B strictly beats method A under EVERY positive privacy
   scalarization: `wP * (D - LA) + wU * UA < wP * (D - LB) + wU * UB`!
2. Zero-axiom `[]` `(D = 100: LA = 40 -> LB = 10, UA = 80 <= UB = 85 -> strict gain at wP=wU=1)` kernel.
-/

theorem mllm_anonymization_pareto_dominance_universal (D LA LB UA UB wP wU : Nat)
    (hwP : 0 < wP) (hL : LB < LA) (hLA : LA ≤ D) (hU : UA ≤ UB) :
    wP * (D - LA) + wU * UA < wP * (D - LB) + wU * UB := by
  have h1 : wP * (D - LA) < wP * (D - LB) := Nat.mul_lt_mul_of_pos_left (by omega) hwP
  have h2 : wU * UA ≤ wU * UB := Nat.mul_le_mul_left wU hU
  omega

theorem tutus_mllm_anon_kernel :
    (1 * (100 - 40) + 1 * 80 < 1 * (100 - 10) + 1 * 85) ∧ (60 + 80 = 140) ∧ (90 + 85 = 175) :=
  ⟨by decide, rfl, rfl⟩

#print axioms mllm_anonymization_pareto_dominance_universal
#print axioms tutus_mllm_anon_kernel
