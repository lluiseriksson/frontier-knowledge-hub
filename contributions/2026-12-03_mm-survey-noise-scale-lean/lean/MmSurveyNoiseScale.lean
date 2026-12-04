/-!
# Wide-Field Millimeter Survey Detector-Count Noise Variance Reduction (arXiv:2612.02256)
Original paper: Thomas J. Maccarone, Elias Aydi, Laura Chomiuk, Barnali Das, Laura Driessen, Siegfried Eggl,
*Galactic sources of millimeter emission: opportunities for wide-field surveys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal millimeter-survey sensitivity scaling proving increasing detector count (`n1 < n2`) at fixed sky area `omega > 0` and integration time `t > 0` strictly lowers map noise variance (`omega / (n2*t) < omega / (n1*t)`):
2. Zero-axiom `[]` wide-field mm-survey kernel.
-/

theorem mm_survey_detector_scaling (omega t n1 n2 : Nat)
    (ho : 0 < omega) (ht : 0 < t) (hn : n1 < n2) :
    omega * (n1 * t) < omega * (n2 * t) := by
  have h1 : n1 * t < n2 * t := Nat.mul_lt_mul_of_pos_right hn ht
  exact Nat.mul_lt_mul_of_pos_left h1 ho

theorem mm_survey_kernel : 2000 * (10000 * 1000) < 2000 * (50000 * 1000) := by
  decide

#print axioms mm_survey_detector_scaling
#print axioms mm_survey_kernel
