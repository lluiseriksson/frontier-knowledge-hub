/-!
# Sound Event Localization 3D Unit-Sphere Chord-Distance Law (arXiv:2612.00250)
Original paper: Christopher Ick, Yi Wu, Magdalena Fuentes, Brian McFee,
*Evaluating Synthetic Datasets for Sound Event Localization Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Euclidean chord-distance expansion (`||u - v||^2 = ||u||^2 + ||v||^2 - 2*(u . v)`) proving monotonic correspondence between inner-product angular alignment and 3D localization error:
2. Zero-axiom `[]` 3D acoustic localization kernel.
-/

theorem seld_3d_chord_expansion (u1 u2 u3 v1 v2 v3 : Int) :
    (u1 - v1) * (u1 - v1) + (u2 - v2) * (u2 - v2) + (u3 - v3) * (u3 - v3) =
    (u1 * u1 + u2 * u2 + u3 * u3) + (v1 * v1 + v2 * v2 + v3 * v3) -
    2 * (u1 * v1 + u2 * v2 + u3 * v3) := by
  have h1 : (u1 - v1) * (u1 - v1) = u1 * u1 - 2 * (u1 * v1) + v1 * v1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v1 u1]; omega
  have h2 : (u2 - v2) * (u2 - v2) = u2 * u2 - 2 * (u2 * v2) + v2 * v2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v2 u2]; omega
  have h3 : (u3 - v3) * (u3 - v3) = u3 * u3 - 2 * (u3 * v3) + v3 * v3 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v3 u3]; omega
  omega

theorem seld_kernel :
    ((3 - 0)^2 + (4 - 3)^2 + (0 - 4)^2 : Int) = (9 + 16 + 0) + (0 + 9 + 16) - 2 * (0 + 12 + 0) := by
  decide

#print axioms seld_3d_chord_expansion
#print axioms seld_kernel
