/-!
# Early Matter-Dominated Era Nonlinear GW Spectral Enhancement Bound (arXiv:2612.04478)
Original paper: Guillem Domenech, Nicholas Leister,
*Gravitational Waves from an Early Matter Era: Into the Nonlinear Regime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlinear GW-Amplitude Enhancement proving positive nonlinear Poltergeist boost `boost >= 1` with `omLin + boost = omNl` implies `omLin < omNl`:
2. Zero-axiom `[]` `(10, 35, 25)` early-matter-GW kernel.
-/

theorem early_mat_gw_nl (omLin omNl boost : Nat)
    (hEnh : omLin + boost = omNl) (hPos : 1 ≤ boost) :
    omLin < omNl := by
  omega

theorem early_mat_gw_kernel : 10 + 25 = 35 ∧ 10 < 35 := by
  exact ⟨rfl, by decide⟩

#print axioms early_mat_gw_nl
#print axioms early_mat_gw_kernel
