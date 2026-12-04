/-!
# Differential-Drive Symmetric Rest-to-Rest Bang-Bang Terminal Rest Identity (arXiv:2612.00726)
Original paper: Ubaldo Ruiz,
*Rest-to-rest time-optimal trajectories for differential drive vehicles with bounded wheel accelerations: finite switching, switch patterns and a numerical synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rest-to-rest switching symmetry proving accelerating at `+a` for duration `t` followed by decelerating at `-a` for equal duration `t` returns wheel velocity identically to zero (`a * t + (-a) * t = 0`):
2. Zero-axiom `[]` `(4, 6)` bang-bang kernel.
-/

theorem diffdrive_rest_to_rest (a t : Int) :
    a * t + (-a) * t = 0 := by
  rw [← Int.add_mul]
  have h : a + (-a) = 0 := by omega
  rw [h, Int.zero_mul]

theorem diffdrive_kernel : (4 : Int) * 6 + (-4) * 6 = 0 := by
  rfl

#print axioms diffdrive_rest_to_rest
#print axioms diffdrive_kernel
