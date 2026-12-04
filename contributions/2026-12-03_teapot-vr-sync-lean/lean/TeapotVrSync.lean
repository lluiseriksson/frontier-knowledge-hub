/-!
# TEAPOT VR Multimodal Kinematics Synchronized Sample-Count Scaling (arXiv:2612.03463)
Original paper: J. Rominger, A. Pourmo, J. Gaus, N. Russwinkel, P. Beckerle, D. Haeufle,
*A dataset of hand and head kinematics, eye-tracking, and task progress during tea preparation in VR*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal synchronized multimodal stream scaling proving `m` streams at rate `f` over duration `t1 + t2` satisfy exact additive sample conservation `m * ((t1 + t2) * f) = m * (t1 * f) + m * (t2 * f)`:
2. Zero-axiom `[]` 90-Hz VR dataset kernel.
-/

theorem teapot_sync_sample_additive (m t1 t2 f : Nat) :
    m * ((t1 + t2) * f) = m * (t1 * f) + m * (t2 * f) := by
  rw [Nat.add_mul, Nat.mul_add]

theorem teapot_kernel : 3 * (120 * 90) = 32400 := by
  rfl

#print axioms teapot_sync_sample_additive
#print axioms teapot_kernel
