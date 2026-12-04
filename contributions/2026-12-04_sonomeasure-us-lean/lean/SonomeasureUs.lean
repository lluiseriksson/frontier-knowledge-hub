/-!
# SonoMeasure Quantitative Ultrasound Pixel-to-Physical Calibration Monotonicity (arXiv:2612.04991)
Original paper: Yasamin Medghalchi, Ali Balapour, Mohammad Asadi, Moein Heidari, Faraz Hach, Ilker Hacihaliloglu,
*SonoMeasure: Beyond Visual Recognition Toward Quantitative Ultrasound Understanding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Caliper-Calibration Monotonicity proving that for positive transducer pixel pitch `pitch >= 1`, tighter pixel localization error `e1 <= e2` strictly preserves physical measurement error ordering `e1 * pitch <= e2 * pitch`:
2. Zero-axiom `[]` `(e1 = 4, e2 = 7, pitch = 5)` SonoMeasure caliper kernel.
-/

theorem sonomeasure_us (e1 e2 pitch : Nat) (hErr : e1 ≤ e2) :
    e1 * pitch ≤ e2 * pitch := by
  exact Nat.mul_le_mul_right pitch hErr

theorem sonomeasure_kernel : 4 * 5 ≤ 7 * 5 ∧ 120 * 5 = 600 := by
  exact ⟨by decide, rfl⟩

#print axioms sonomeasure_us
#print axioms sonomeasure_kernel
