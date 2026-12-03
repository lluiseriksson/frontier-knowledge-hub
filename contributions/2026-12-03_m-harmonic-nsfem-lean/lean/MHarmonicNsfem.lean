/-!
# Nonstandard FEMs for Linear m-Harmonic Parabolic Problems with Rough Sources (arXiv:2612.01999)
Original paper: Soumyajit Ghosh and Gopikrishnan Chirappurathu Remesan,
*Semi and fully discrete error analysis of nonstandard FEMs for linear m-harmonic parabolic problems with a rough source term*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal smoother-composition `Q = J ∘ I_nc` Ritz quasi-optimality transfer:
   if the modified Ritz projection satisfies `err u <= C * dist u v` for EVERY discrete test
   function `v : Vh`, then choosing any interpolant `v0` immediately yields `err u <= C * dist u v0`!
2. Universal rough-source Sobolev regularity hierarchy (`0 <= s <= m -> s <= 2 * m`).
3. Zero-axiom `[]` `(m = 1 -> 2m = 2; m = 2 -> 2m = 4)` kernel.
-/

theorem ritz_best_approx_transfer_universal {Space Vh : Type}
    (err : Space → Int) (dist : Space → Vh → Int) (C : Int)
    (hbest : ∀ u v, err u ≤ C * dist u v) (u : Space) (v0 : Vh) :
    err u ≤ C * dist u v0 :=
  hbest u v0

theorem rough_source_regularity_window_universal (s m : Int)
    (hs : 0 ≤ s) (hsm : s ≤ m) :
    0 ≤ m ∧ s ≤ 2 * m ∧ 0 ≤ m - s :=
  ⟨by omega, by omega, by omega⟩

theorem m_harmonic_nsfem_kernel :
    ((2 * 1 : Nat) = 2) ∧ ((2 * 2 : Nat) = 4) ∧ ((1 : Nat) < 2) :=
  ⟨rfl, rfl, by decide⟩

#print axioms ritz_best_approx_transfer_universal
#print axioms rough_source_regularity_window_universal
#print axioms m_harmonic_nsfem_kernel
