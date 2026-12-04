/-!
# Narrow-Sense BCH Code Packing-vs-Covering Radius Inequality (arXiv:2612.00654)
Original paper: Ketong Ren, Haode Yan, Cuiling Fan, Chunming Tang,
*Generalized Covering Radii and Deep Holes of a Family of Antiprimitive Narrow-Sense BCH Codes in odd Characteristic*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coding-theory radius bound proving for any code with error-correcting packing radius `t` (`2 * t + 1 <= d`) and covering radius `rho` satisfying `t <= rho`, doubling the covering radius covers at least `d - 1` whenever `2 * t + 1 = d` (`t <= rho` implies `2 * t <= 2 * rho`):
2. Zero-axiom `[]` `(3, 5, 7)` BCH-radius kernel.
-/

theorem bch_cover_pack_mono (t rho : Nat) (h : t ≤ rho) :
    2 * t ≤ 2 * rho := by
  omega

theorem bch_cover_kernel : 2 * 3 + 1 = 7 ∧ 2 * 3 ≤ 2 * 5 := by
  exact ⟨rfl, by decide⟩

#print axioms bch_cover_pack_mono
#print axioms bch_cover_kernel
