/-!
# Lightweight NR-VQA Trainable-Range Control Clamping Soundness (arXiv:2612.03138)
Original paper: Sungman Hong, Yujeong Sim, Jinsoo Jeong, Sojung Lee,
*Lightweight No-Reference Video Quality Assessment for Consumer Devices With Dual Heterogeneously Pre-Trained CNNs and Trainable-Range Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal range-clamping soundness proving `clamp(lo, hi, y)` lies inside `[lo, hi]` for ALL raw predictions `y : Int` (when `lo <= hi`) and leaves in-range predictions identically unchanged:
2. Zero-axiom `[]` MOS `[1, 5]` range-control kernel.
-/

def clampI (lo hi y : Int) : Int :=
  if y < lo then lo else if hi < y then hi else y

theorem nrvqa_clamp_in_bounds (lo hi y : Int) (h : lo ≤ hi) :
    lo ≤ clampI lo hi y ∧ clampI lo hi y ≤ hi := by
  unfold clampI
  constructor
  · split
    · omega
    · split <;> omega
  · split
    · omega
    · split <;> omega

theorem nrvqa_clamp_in_range_id (lo hi y : Int) (h1 : lo ≤ y) (h2 : y ≤ hi) :
    clampI lo hi y = y := by
  unfold clampI
  split
  · omega
  · split <;> omega

theorem nrvqa_kernel : clampI 1 5 (-2) = 1 ∧ clampI 1 5 3 = 3 ∧ clampI 1 5 8 = 5 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms nrvqa_clamp_in_bounds
#print axioms nrvqa_clamp_in_range_id
#print axioms nrvqa_kernel
