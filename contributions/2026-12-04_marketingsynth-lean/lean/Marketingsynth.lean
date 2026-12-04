/-!
# MarketingSynth Calibrated Synthetic-Audience Stratum-Weight Conservation (arXiv:2612.05544)
Original paper: Jinyi Ye, Sunav Choudhary, Ishita Dasgupta, Mustafa Doga Dogan,
*MarketingSynth: Grounding and Calibrating Synthetic Audiences for Marketing Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stratified-Calibration Simplex Conservation proving synthetic demographic strata `w1 + w2 + w3 = W` weighted over per-stratum response rates `r1, r2, r3 <= Rmax` obey `w1 * r1 + w2 * r2 + w3 * r3 <= W * Rmax`:
2. Zero-axiom `[]` `(w = (25,35,40), r = (60,70,80), Rmax = 100)` MarketingSynth kernel.
-/

theorem marketingsynth (w1 w2 w3 W r1 r2 r3 rMax : Nat)
    (hW : w1 + w2 + w3 = W)
    (h1 : r1 ≤ rMax) (h2 : r2 ≤ rMax) (h3 : r3 ≤ rMax) :
    w1 * r1 + w2 * r2 + w3 * r3 ≤ W * rMax := by
  have hD : W * rMax = w1 * rMax + w2 * rMax + w3 * rMax := by
    rw [← hW, Nat.add_mul, Nat.add_mul]
  have m1 : w1 * r1 ≤ w1 * rMax := Nat.mul_le_mul_left w1 h1
  have m2 : w2 * r2 ≤ w2 * rMax := Nat.mul_le_mul_left w2 h2
  have m3 : w3 * r3 ≤ w3 * rMax := Nat.mul_le_mul_left w3 h3
  omega

theorem marketingsynth_kernel : 25 * 60 + 35 * 70 + 40 * 80 ≤ 100 * 100 := by
  decide

#print axioms marketingsynth
#print axioms marketingsynth_kernel
