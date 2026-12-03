/-!
# Net Clinical Benefit Decision Tipping Point & Harm-Weight Monotonicity (arXiv:2612.01988)
Original paper: Federico Macchiavelli Girón, Andrea B. Troxel, and Thaddeus Tarpey,
*A Bayesian Joint Modeling Framework for Estimating Net Clinical Benefit Across Mixed Clinical Endpoints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Net Clinical Benefit (NCB) strict monotonicity & tipping-point sign theorem:
   for benefit `dB`, harm `dH > 0`, and harm-aversion weights `w1 < w2`, proves:
   - `dB - w2 * dH < dB - w1 * dH` (strict monotone decline in harm weight),
   - `0 < dB - w1 * dH ↔ w1 * dH < dB` (exact decision threshold `w < dB / dH`!).
2. Zero-axiom `[]` `(dB=3, dH=1: w=2 -> NCB=+1 > 0; w=3 -> NCB=0; w=4 -> NCB=-1 < 0)` kernel.
-/

theorem net_clinical_benefit_mono_and_threshold_universal (dB dH w1 w2 : Int)
    (hH : 0 < dH) (hw : w1 < w2) :
    dB - w2 * dH < dB - w1 * dH ∧ (0 < dB - w1 * dH ↔ w1 * dH < dB) := by
  have hdiff : (dB - w1 * dH) - (dB - w2 * dH) = (w2 - w1) * dH := by
    rw [Int.sub_mul w2 w1 dH]; omega
  have hpos : 0 < (w2 - w1) * dH := Int.mul_pos (by omega) hH
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem net_clin_benefit_kernel :
    ((0 : Int) < 3 - 2 * 1) ∧ ((3 - 3 * 1 : Int) = 0) ∧ ((3 - 4 * 1 : Int) < 0) :=
  ⟨by decide, rfl, by decide⟩

#print axioms net_clinical_benefit_mono_and_threshold_universal
#print axioms net_clin_benefit_kernel
