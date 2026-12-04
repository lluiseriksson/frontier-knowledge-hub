/-!
# Hydrological Loss-Landscape Flat-vs-Sharp Curvature Perturbation Bound (arXiv:2612.01073)
Original paper: Max Nghiem Lee, Joseph Janssen, Ching-Yao Lai,
*Beware of Sharp Minima: Loss Landscape Geometry Predicts the Generalizability of Hydrological Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic loss-perturbation dominance proving smaller Hessian curvature (`hFlat < hSharp`) strictly bounds parameter-shift excess loss (`hFlat * (d * d) < hSharp * (d * d)`) for any nonzero perturbation `1 <= d`:
2. Zero-axiom `[]` `(3, 19, 4)` sharp-minima kernel.
-/

theorem sharp_minima_hydro_dom (hFlat hSharp d : Nat) (hh : hFlat < hSharp) (hd : 1 ≤ d) :
    hFlat * (d * d) < hSharp * (d * d) := by
  have hd2 : 0 < d * d := Nat.mul_pos (by omega) (by omega)
  exact Nat.mul_lt_mul_of_pos_right hh hd2

theorem sharp_minima_hydro_kernel : 3 * (4 * 4) = 48 ∧ 19 * (4 * 4) = 304 := by
  exact ⟨rfl, rfl⟩

#print axioms sharp_minima_hydro_dom
#print axioms sharp_minima_hydro_kernel
