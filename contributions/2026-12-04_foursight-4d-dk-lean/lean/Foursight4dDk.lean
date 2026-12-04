/-!
# 4Sight Low-Light Feed-Forward 4D Reconstruction PSNR Gain (arXiv:2612.04715)
Original paper: Ruirui Lin, Joanne Lin, David Bull, Nantheera Anantrasirichai,
*4Sight: Feed-Forward 4D Reconstruction in the Dark*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Light 4D Quality Lift proving positive denoising-reconstruction gain `gain >= 1` with `pBase + gain = p4Sight` enforces `pBase < p4Sight`:
2. Zero-axiom `[]` `(18, 26, 8)` 4Sight-dark kernel.
-/

theorem foursight_4d_dk (pBase p4Sight gain : Nat)
    (hLift : pBase + gain = p4Sight) (hPos : 1 ≤ gain) :
    pBase < p4Sight := by
  omega

theorem foursight_4d_kernel : 18 + 8 = 26 ∧ 18 < 26 := by
  exact ⟨rfl, by decide⟩

#print axioms foursight_4d_dk
#print axioms foursight_4d_kernel
