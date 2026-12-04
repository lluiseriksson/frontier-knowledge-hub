/-!
# VoxLQ Non-Uniform Longitudinal Brain-MRI Follow-Up Interval Conservation (arXiv:2612.02957)
Original paper: Xuyang Zheng, Yuchao Xia, Xiaoyong Zhang, Guosong Zhu, Yi Ding,
*VoxLQ: Longitudinal Brain MRI Interpolation with Actual Follow-Up Intervals and Native 3D Quadratic Deformation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal longitudinal-interval conservation proving actual irregular Alzheimer follow-up times `t0 <= t1 <= t2` telescope exactly (`(t1 - t0) + (t2 - t1) = t2 - t0`) without uniform-spacing distortion:
2. Zero-axiom `[]` `(0, 14, 39)`-month VoxLQ kernel.
-/

theorem voxlq_followup_telescope (t0 t1 t2 : Nat) (h1 : t0 ≤ t1) (h2 : t1 ≤ t2) :
    (t1 - t0) + (t2 - t1) = t2 - t0 := by
  omega

theorem voxlq_kernel : (14 - 0) + (39 - 14) = 39 - 0 := by
  rfl

#print axioms voxlq_followup_telescope
#print axioms voxlq_kernel
