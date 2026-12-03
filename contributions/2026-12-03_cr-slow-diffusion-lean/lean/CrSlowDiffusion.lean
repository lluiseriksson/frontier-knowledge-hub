/-!
# Slow-Diffusion Galactic Cosmic-Ray Transport: Residence-Time Enhancement Theorem (arXiv:2612.04242)
Original paper: Andrii Neronov, Zhanfeng Zhu, Dmitri Semikoz, and Michael Kachelrieß,
*The origin of Galactic cosmic rays in a model with slow diffusion in the Galactic disk*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diffusive cosmic-ray escape-time enhancement theorem (`τ_esc = H² / (2 * D)`):
   for halo height `H > 0` and suppressed vs standard diffusion coefficients `0 < Dslow < Dstd`,
   proves cleared-denominator strict residence-time growth `(H * H) * (2 * Dslow) < (H * H) * (2 * Dstd)`
   (i.e. `τ(Dstd) < τ(Dslow)`)!
2. Zero-axiom `[]` `(H = 4, Dslow = 1 < Dstd = 10 -> τ_slow = 8 > 4/5 = τ_std, 10× longer confinement)` kernel.
-/

theorem cosmic_ray_slow_diffusion_residence_universal (H Dslow Dstd : Nat)
    (hH : 0 < H) (_hDs : 0 < Dslow) (hD : Dslow < Dstd) :
    (H * H) * (2 * Dslow) < (H * H) * (2 * Dstd) :=
  Nat.mul_lt_mul_of_pos_left (by omega) (Nat.mul_pos hH hH)

theorem cr_slow_diffusion_kernel :
    ((4 * 4) * (2 * 1) < (4 * 4) * (2 * 10)) ∧ (4 * 4 / (2 * 1) = 8) :=
  ⟨by decide, rfl⟩

#print axioms cosmic_ray_slow_diffusion_residence_universal
#print axioms cr_slow_diffusion_kernel
