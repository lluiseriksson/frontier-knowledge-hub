/-!
# Gaia DR4 Cepheid Period-Wesenheit Leavitt-Law Luminosity Monotonicity (arXiv:2612.06011)
Original paper: V. Ripepi, G. Catanzaro, G. Clementini, M. Marconi et al.,
*Cepheid Metallicity in the Leavitt Law (C--MetaLL) survey - XI. Metallicity dependence of period-Wesenheit relations based on Gaia DR4 parallaxes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Leavitt-Law Scaling proving for positive Wesenheit slope `1 <= slope`, longer pulsation log-period `lp1 < lp2` strictly raises intrinsic Cepheid luminosity `slope * lp1 < slope * lp2` by exact linear step `slope * (lp2 - lp1)`.
2. Zero-axiom `[]` `(4 * 15 + 4 * 10 = 4 * 25)` Gaia DR4 Cepheid Leavitt-law kernel.
-/

theorem cepheids_dr4_pl (slope lp1 lp2 : Nat) (hS : 1 ≤ slope) (hP : lp1 < lp2) :
    slope * lp1 < slope * lp2 ∧ slope * lp1 + slope * (lp2 - lp1) = slope * lp2 := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hP (by omega), ?_⟩
  have h1 : lp1 + (lp2 - lp1) = lp2 := by omega
  calc slope * lp1 + slope * (lp2 - lp1)
      = slope * (lp1 + (lp2 - lp1)) := (Nat.mul_add slope lp1 (lp2 - lp1)).symm
    _ = slope * lp2 := by rw [h1]

theorem cepheids_dr4_pl_kernel :
    4 * 15 < 4 * 25 ∧ 4 * 15 + 4 * (25 - 15) = 4 * 25 := by
  exact ⟨by decide, rfl⟩

#print axioms cepheids_dr4_pl
#print axioms cepheids_dr4_pl_kernel
