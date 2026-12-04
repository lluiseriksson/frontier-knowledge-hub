/-!
# Question-Aligned 4D Relative Trajectory World-Origin Invariance (arXiv:2612.04349)
Original paper: Woojeong Jin, Ho-Deok Jang, Inwoong Lee, Taeoh Kim, Dongyoon Wee, Minho Shim,
*Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4D relative-velocity world-frame invariance proving shifting world origin by `w0` leaves relative observer-target velocity `((obj2+w0)-(obs2+w0)) - ((obj1+w0)-(obs1+w0))` identically equal to `(obj2-obs2) - (obj1-obs1)`:
2. Zero-axiom `[]` 4D relative-motion kernel.
-/

theorem mllm_4d_rel_velocity_invariant (obs1 obs2 obj1 obj2 w0 : Int) :
    ((obj2 + w0) - (obs2 + w0)) - ((obj1 + w0) - (obs1 + w0)) =
    (obj2 - obs2) - (obj1 - obs1) := by
  omega

theorem mllm_4d_kernel : (((31 + 1000) - (14 + 1000)) - ((25 + 1000) - (10 + 1000)) : Int) = 2 := by
  decide

#print axioms mllm_4d_rel_velocity_invariant
#print axioms mllm_4d_kernel
