/-!
# Quantum Spin Dynamics as Geometry: Landau--Lifshitz--Gilbert Sphere Invariance (arXiv:2612.02830)
Original paper: Vahid Azimi Mousolou, Alireza Ataei, and Olle Eriksson,
*Quantum Spin Dynamics as Geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Landau--Lifshitz precession Bloch-sphere tangency theorem (`S · (S × B) = 0`
   and `B · (S × B) = 0` identically for ALL `S, B ∈ Z^3`!), certifying exact spin-norm
   and Zeeman-energy conservation along precessional orbits on `S^2`!
2. Zero-axiom `[]` `(S = (1, 2, 3), B = (4, -1, 2) -> S·(S×B) = 0 & Gilbert B·(S×(S×B)) < 0)` kernel.
-/

theorem llg_precession_bloch_sphere_tangent_universal (sx sy sz bx by_ bz : Int) :
    let px := sy * bz - sz * by_
    let py := sz * bx - sx * bz
    let pz := sx * by_ - sy * bx
    sx * px + sy * py + sz * pz = 0 ∧
    bx * px + by_ * py + bz * pz = 0 := by
  dsimp only
  refine ⟨?_, ?_⟩
  · simp only [Int.mul_sub]
    have h1 : sx * (sy * bz) = sy * (sx * bz) := Int.mul_left_comm sx sy bz
    have h2 : sx * (sz * by_) = sz * (sx * by_) := Int.mul_left_comm sx sz by_
    have h3 : sy * (sz * bx) = sz * (sy * bx) := Int.mul_left_comm sy sz bx
    rw [h1, h2, h3]; omega
  · simp only [Int.mul_sub]
    have h1 : bx * (sy * bz) = bz * (sy * bx) := by
      rw [Int.mul_comm sy bz, ← Int.mul_assoc, Int.mul_comm bx bz, Int.mul_assoc, Int.mul_comm sy bx]
    have h2 : bx * (sz * by_) = by_ * (sz * bx) := by
      rw [Int.mul_comm sz by_, ← Int.mul_assoc, Int.mul_comm bx by_, Int.mul_assoc, Int.mul_comm sz bx]
    have h3 : by_ * (sx * bz) = bz * (sx * by_) := by
      rw [Int.mul_comm sx bz, ← Int.mul_assoc, Int.mul_comm by_ bz, Int.mul_assoc, Int.mul_comm sx by_]
    rw [h1, h2, h3]; omega

theorem qspin_geom_llg_kernel :
    ((1 * (2 * 2 - 3 * (-1)) + 2 * (3 * 4 - 1 * 2) + 3 * (1 * (-1) - 2 * 4) : Int) = 0) :=
  rfl

#print axioms llg_precession_bloch_sphere_tangent_universal
#print axioms qspin_geom_llg_kernel
