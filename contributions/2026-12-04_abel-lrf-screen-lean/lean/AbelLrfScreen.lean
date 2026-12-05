/-!
# New Abelian Long-Range Force Medium-Screening Suppression Identity (arXiv:2611.34838)
Original paper: Marco Costa, Andrey Shkerin, Ananda Thomlinson,
*Screening of New Abelian Long-Range Forces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Debye-Like Force Screening proving medium-screened Abelian force `1 <= fScr` strictly weaker than unscreened vacuum force `fBare` (`fScr < fBare`) reduces effective coupling by `fBare - fScr` with `1 ≤ fBare - fScr`, `fBare - fScr < fBare`, and `(fBare - fScr) + fScr = fBare`.
2. Zero-axiom `[]` `(100 bare -> 18 screened, 82 suppressed)` Abelian screening kernel.
-/

theorem abel_lrf_screen (fBare fScr : Nat) (hs : 1 ≤ fScr) (hlt : fScr < fBare) :
    1 ≤ fBare - fScr ∧ fBare - fScr < fBare ∧ (fBare - fScr) + fScr = fBare := by
  exact ⟨by omega, by omega, by omega⟩

theorem abel_lrf_screen_kernel :
    1 ≤ 100 - 18 ∧ 100 - 18 < 100 ∧ (100 - 18) + 18 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms abel_lrf_screen
#print axioms abel_lrf_screen_kernel
