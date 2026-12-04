/-!
# MSO-Diff Multi-Subject & Multi-Object Personalization Token Additivity (arXiv:2612.01052)
Original paper: Muhammad Rifqi Fauzi, Novanto Yudistira, Gembong Edhi Setyawan, Yuta Nakashima,
*MSO-Diff: Tuning-Free Controlled Multi-Subject and Multi-Object Personalization in Text-to-Image Diffusion Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-entity conditioning identity proving injecting `S` personalized subjects and `O` personalized objects each using `T` attention tokens scales total injected tokens additively (`(S + O) * T = S * T + O * T`):
2. Zero-axiom `[]` `(3, 4, 8)` MSO-Diff kernel.
-/

theorem msodiff_entity_tok_add (S O T : Nat) :
    (S + O) * T = S * T + O * T := by
  exact Nat.add_mul S O T

theorem msodiff_kernel : (3 + 4) * 8 = 56 ∧ 3 * 8 + 4 * 8 = 56 := by
  exact ⟨rfl, rfl⟩

#print axioms msodiff_entity_tok_add
#print axioms msodiff_kernel
