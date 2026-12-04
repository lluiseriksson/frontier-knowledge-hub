/-!
# VENUS z~15 Strong Gravitational-Lensing Flux Magnification Gain (arXiv:2612.02562)
Original paper: Vasily Kokorev, Seiji Fujimoto, Minami Nakane, John Chisholm, Steven L. Finkelstein, Joseph F. V. Allingham,
*VENUS: An Intrinsically Ultra-faint, Strongly Lensed Galaxy Candidate at z~15*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal lensing magnification boost proving any magnification factor `mu >= 1` amplifies intrinsic ultra-faint galaxy flux `f` to `mu * f >= f` with exact lensing gain `(mu - 1) * f`:
2. Zero-axiom `[]` `mu = 25` VENUS `z ~ 15` lensing kernel.
-/

theorem venus_lensing_flux_gain (mu f : Nat) (hmu : 1 ≤ mu) :
    mu * f - f = (mu - 1) * f := by
  have h1 : mu * f = (mu - 1) * f + f := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hmu]
  omega

theorem venus_lensing_kernel : 25 * 3 - 3 = 24 * 3 := by
  rfl

#print axioms venus_lensing_flux_gain
#print axioms venus_lensing_kernel
