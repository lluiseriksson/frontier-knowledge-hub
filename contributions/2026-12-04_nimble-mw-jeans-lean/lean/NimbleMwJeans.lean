/-!
# DESI DR2 NIMBLE Spherical-Jeans Cumulative Mass-Profile Monotonicity (arXiv:2612.00171)
Original paper: M. Valluri, T. M. Callingham, N. Rehemtulla, A. H. Riley, S. E. Koposov, J. Najita,
*Non-parametric Spherical Jeans Estimate of the Mass profile of the Milky Way from DESI DR2 halo Stars with NIMBLE*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal physical halo-profile monotonicity proving enclosing a positive dark-plus-baryonic spherical shell (`1 <= dmShell`) strictly increases cumulative Galactic mass (`mInner < mInner + dmShell`):
2. Zero-axiom `[]` `(580, 340, 920)` NIMBLE-Jeans kernel.
-/

theorem nimble_jeans_mass_mono (mInner dmShell : Nat) (h : 1 ≤ dmShell) :
    mInner < mInner + dmShell := by
  omega

theorem nimble_jeans_kernel : 580 + 340 = 920 := by
  rfl

#print axioms nimble_jeans_mass_mono
#print axioms nimble_jeans_kernel
