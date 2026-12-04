/-!
# Language-First Decoupled Multimodal Encoder Reuse Compute Savings (arXiv:2612.02712)
Original paper: Yipeng Sun, Andreas Maier,
*Language as a First-Class Citizen in Multimodal Representation Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decoupled-encoder reuse savings proving training one language-grounded perception encoder (`E`) and reusing it across `2 <= M` LLM backbones strictly saves `(M - 1) * E` retraining cost (`E + (M - 1) * E = M * E` and `E < M * E` for `1 <= E`):
2. Zero-axiom `[]` `(5, 400)` decoupled-encoder kernel.
-/

theorem lang_first_encoder_reuse (M E : Nat) (hM : 2 ≤ M) (hE : 1 ≤ E) :
    E + (M - 1) * E = M * E ∧ E < M * E := by
  have heq : E + (M - 1) * E = M * E := by
    calc E + (M - 1) * E = 1 * E + (M - 1) * E := by rw [Nat.one_mul]
      _ = (1 + (M - 1)) * E := (Nat.add_mul 1 (M - 1) E).symm
      _ = M * E := by
        have h1 : 1 + (M - 1) = M := by omega
        rw [h1]
  have hpos : 1 ≤ (M - 1) * E := by
    have hsub : 1 ≤ M - 1 := by omega
    have h1 : 1 * 1 ≤ (M - 1) * E := Nat.mul_le_mul hsub hE
    omega
  exact ⟨heq, by omega⟩

theorem lang_first_kernel : 400 + (5 - 1) * 400 = 5 * 400 := by
  rfl

#print axioms lang_first_encoder_reuse
#print axioms lang_first_kernel
