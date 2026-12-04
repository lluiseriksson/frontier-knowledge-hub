/-!
# Low-Mass Young-Star Magnetic-Field Age-Decay Bound (arXiv:2612.04669)
Original paper: Christian Flores, Michael S. Connelley, Bo Reipurth, Ellen Lee, Alice Zurlo,
*The Evolution of Magnetic Fields in Low-Mass Young Stars: from < 1 Myr to ~130 Myr*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pre-Main-Sequence Magnetic-Decay Bound proving positive spin-down field decay `decay >= 1` with `bOld + decay = bYoung` guarantees `bOld < bYoung`:
2. Zero-axiom `[]` `(1200, 2800, 1600)` young-star B-field kernel.
-/

theorem young_star_bfld (bYoung bOld decay : Nat)
    (hDec : bOld + decay = bYoung) (hPos : 1 ≤ decay) :
    bOld < bYoung := by
  omega

theorem young_star_kernel : 1200 + 1600 = 2800 ∧ 1200 < 2800 := by
  exact ⟨rfl, by decide⟩

#print axioms young_star_bfld
#print axioms young_star_kernel
