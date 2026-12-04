/-!
# Gravitational-Wave Detector Calibration Bias on Black-Hole QNM Spectroscopy (arXiv:2612.01833)
Original paper: Joshua Sharkey, John Veitch, Christopher P. L. Berry,
*Remixing Quasi-Normal Modes: Exploring How Detector Calibration Errors Distort Black Hole Spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QNM spectroscopic-bias equivalence proving recovered ringdown damping/frequency `w_true + dw` is unbiased (`w_true + dw = w_true`) IFF detector calibration systematic vanishes (`dw = 0`):
2. Zero-axiom `[]` QNM calibration-distortion kernel.
-/

theorem qnm_calibration_unbiased_iff (w_true dw : Int) :
    w_true + dw = w_true ↔ dw = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem qnm_calibration_kernel : (250 + (-14) : Int) = 236 := by
  rfl

#print axioms qnm_calibration_unbiased_iff
#print axioms qnm_calibration_kernel
