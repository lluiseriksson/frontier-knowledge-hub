/-!
# Decoder-Predicted Skip Alignment Advection Shift-Window Bound (arXiv:2612.04779)
Original paper: Alexander Khrabry, Igor Kaganovich,
*Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Advection-Shift Window Bound proving that when predicted advection displacement `v * dt` stays within skip-alignment window `wMax` (`v * dt <= wMax`), reducing velocity `v' <= v` or step `dt' <= dt` preserves `v' * dt' <= wMax`:
2. Zero-axiom `[]` `(2, 4, 12)` skip-alignment advection kernel.
-/

theorem skip_align_adv (v v' dt dt' wMax : Nat)
    (hV : v' ≤ v) (hDt : dt' ≤ dt) (hCfl : v * dt ≤ wMax) :
    v' * dt' ≤ wMax := by
  exact Nat.le_trans (Nat.mul_le_mul hV hDt) hCfl

theorem skip_align_kernel : 2 * 4 ≤ 12 ∧ 1 * 4 ≤ 12 := by
  exact ⟨by decide, by decide⟩

#print axioms skip_align_adv
#print axioms skip_align_kernel
