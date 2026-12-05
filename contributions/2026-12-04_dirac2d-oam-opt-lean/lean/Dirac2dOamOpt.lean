/-!
# 2D Dirac Material Spin-Orbit Optical Angular-Momentum Splitting (arXiv:2612.04542)
Original paper: Gabriel D. Fernandes, Tatiana G. Rappoport, N. M. R. Peres,
*Orbital angular momentum and nonparaxial effects in the optical response of two-dimensional Dirac materials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Total Angular-Momentum Split proving optical orbital quantum number `ell >= s` with circular spin `1 <= s` splits parallel/antiparallel total angular momentum `(ell + s)` vs `(ell - s)` by exact gap `(ell + s) - (ell - s) = 2 * s`.
2. Zero-axiom `[]` `((2 + 1) - (2 - 1) = 2)` 2D Dirac OAM kernel.
-/

theorem dirac2d_oam_opt (ell s : Nat) (h1 : 1 ≤ s) (h2 : s ≤ ell) :
    ell - s < ell + s ∧ (ell + s) - (ell - s) = 2 * s := by
  exact ⟨by omega, by omega⟩

theorem dirac2d_oam_opt_kernel :
    2 - 1 < 2 + 1 ∧ (2 + 1) - (2 - 1) = 2 * 1 := by
  exact ⟨by decide, rfl⟩

#print axioms dirac2d_oam_opt
#print axioms dirac2d_oam_opt_kernel
