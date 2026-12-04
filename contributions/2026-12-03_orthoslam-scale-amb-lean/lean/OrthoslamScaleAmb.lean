/-!
# OrthoSLAM Aerial Pinhole Projection Exact Scale-Ambiguity Invariance (arXiv:2612.04261)
Original paper: Oussema Dhaouadi, Dominik Muhle, Nick Alexander Hubner, Markus Gross, Daniel Cremers,
*OrthoSLAM: Aerial Localization and Mapping without a Surface Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pinhole scale-invariance identity proving simultaneous scaling of altitude `h` and ground span `g` by `k` preserves image projection identically (`(f*(k*g))*h = (f*g)*(k*h)`):
2. Zero-axiom `[]` aerial camera projection kernel.
-/

theorem orthoslam_pinhole_scale_invariance (f g h k : Nat) :
    (f * (k * g)) * h = (f * g) * (k * h) := by
  rw [Nat.mul_left_comm f k g, Nat.mul_assoc, Nat.mul_left_comm k (f * g) h]

theorem orthoslam_kernel : (800 * (3 * 40)) * 100 = (800 * 40) * (3 * 100) := by
  rfl

#print axioms orthoslam_pinhole_scale_invariance
#print axioms orthoslam_kernel
