/-!
# AI Screening & the Promotion Pipeline: Talent-Gap Compression & SNR Erosion (arXiv:2612.01082)
Original paper: Benson Tsz Kin Leung,
*Artificial Intelligence, Screening, and the Promotion Pipeline*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AI-compression screening-gap & squared-SNR erosion theorem:
   for high/low talent outputs `yL < yH` and AI boosts `dH < dL` (larger lift for less able juniors)
   preserving rank `yL + dL < yH + dH`, proves BOTH:
   - Linear screening gap strictly shrinks: `(yH + dH) - (yL + dL) < yH - yL`,
   - Squared signal-to-noise numerator strictly shrinks: `((yH + dH) - (yL + dL))^2 < (yH - yL)^2`!
2. Zero-axiom `[]` `(yH=10, yL=4, dH=1, dL=4 -> gap drops 6 -> 3, SNR drops 36 -> 9 = 1/4)` kernel.
-/

theorem ai_junior_compression_erodes_screening_snr_universal (yH yL dH dL : Int)
    (hord : yL + dL < yH + dH) (hcomp : dH < dL) :
    (yH + dH) - (yL + dL) < yH - yL ∧
    ((yH + dH) - (yL + dL)) * ((yH + dH) - (yL + dL)) < (yH - yL) * (yH - yL) := by
  have hg1_pos : 0 < (yH + dH) - (yL + dL) := by omega
  have hlt : (yH + dH) - (yL + dL) < yH - yL := by omega
  generalize hg1 : (yH + dH) - (yL + dL) = g1 at hg1_pos hlt ⊢
  generalize hg0 : yH - yL = g0 at hlt ⊢
  have hdiff : g0 * g0 - g1 * g1 = (g0 - g1) * (g0 + g1) := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : g1 * g0 = g0 * g1 := Int.mul_comm g1 g0
    rw [hc]; omega
  have hpos : 0 < (g0 - g1) * (g0 + g1) := Int.mul_pos (by omega) (by omega)
  exact ⟨hlt, by omega⟩

theorem ai_promo_screen_kernel :
    (((10 + 1) - (4 + 4) : Int) = 3) ∧ ((3 * 3 : Int) < 6 * 6) :=
  ⟨rfl, by decide⟩

#print axioms ai_junior_compression_erodes_screening_snr_universal
#print axioms ai_promo_screen_kernel
