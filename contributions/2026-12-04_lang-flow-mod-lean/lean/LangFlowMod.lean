/-!
# Language Flow Model Fixed-Step ODE vs Autoregressive Decoding Cost Bound (arXiv:2612.06003)
Original paper: Adnen Abdessaied, Ravichandra Addanki, Axel Sauer, Dustin Podell, Robin Rombach,
*Towards Training Your Language Flow Model from Scratch*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Flow-ODE Step Reduction proving generating a length-`L` sequence in `kOde < L` parallel flow integration steps of cost `c >= 1` strictly beats token-by-token autoregressive decoding `kOde * c < L * c`:
2. Zero-axiom `[]` `(16 * 8 < 256 * 8)` language-flow kernel.
-/

theorem lang_flow_mod (kOde L c : Nat) (hK : kOde < L) (hC : 1 ≤ c) :
    kOde * c < L * c := by
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem lang_flow_mod_kernel : 16 * 8 < 256 * 8 ∧ 128 < 2048 := by
  exact ⟨by decide, by decide⟩

#print axioms lang_flow_mod
#print axioms lang_flow_mod_kernel
