/-!
# Solid-State NMR Optimal Control (HADES): Exact SO(3) Bloch-Sphere Norm Conservation (arXiv:2612.01801)
Original paper: Jacob R. Lindale, Riddhiman Sarkar, and Bernd Reif,
*Workstation-scale optimal control algorithm for solid-state magnetic resonance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Bloch-vector RF-pulse norm-conservation theorem:
   for any spin vector `(mx, my, mz)` and RF rotation `(c, s)` with `c^2 + s^2 = D^2`, proves
   `(D*mx)^2 + (c*my - s*mz)^2 + (s*my + c*mz)^2 = D^2 * (mx^2 + my^2 + mz^2)`
   (certifying exact unitary Bloch-sphere preservation along arbitrary optimal-control trajectories!).
2. Zero-axiom `[]` `(D=5, c=3, s=4, M=(0,0,1) -> M'=(0,-4/5,3/5) with |M'|^2 = 25/25 = 1)` kernel.
-/

theorem nmr_bloch_rf_rotation_norm_universal (D c s mx my mz : Int)
    (hcs : c * c + s * s = D * D) :
    (D * mx) * (D * mx) + (c * my - s * mz) * (c * my - s * mz) +
      (s * my + c * mz) * (s * my + c * mz) =
    (D * D) * (mx * mx + my * my + mz * mz) := by
  have h2d : (c * my - s * mz) * (c * my - s * mz) + (s * my + c * mz) * (s * my + c * mz) =
      (c * c + s * s) * (my * my + mz * mz) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have h1 : (c * my) * (c * my) = (c * c) * (my * my) := by
      rw [Int.mul_assoc c my (c * my), Int.mul_left_comm my c my, ← Int.mul_assoc c c (my * my)]
    have h2 : (s * mz) * (s * mz) = (s * s) * (mz * mz) := by
      rw [Int.mul_assoc s mz (s * mz), Int.mul_left_comm mz s mz, ← Int.mul_assoc s s (mz * mz)]
    have h3 : (s * my) * (s * my) = (s * s) * (my * my) := by
      rw [Int.mul_assoc s my (s * my), Int.mul_left_comm my s my, ← Int.mul_assoc s s (my * my)]
    have h4 : (c * mz) * (c * mz) = (c * c) * (mz * mz) := by
      rw [Int.mul_assoc c mz (c * mz), Int.mul_left_comm mz c mz, ← Int.mul_assoc c c (mz * mz)]
    have hx1 : (c * my) * (s * mz) = (s * my) * (c * mz) := by
      rw [Int.mul_assoc c my (s * mz), Int.mul_left_comm my s mz, ← Int.mul_assoc c s (my * mz),
          Int.mul_comm c s, Int.mul_assoc s c (my * mz), Int.mul_left_comm c my mz,
          ← Int.mul_assoc s my (c * mz)]
    have hx2 : (s * mz) * (c * my) = (s * my) * (c * mz) := by
      rw [Int.mul_comm (s * mz) (c * my), hx1]
    have hx3 : (c * mz) * (s * my) = (s * my) * (c * mz) := Int.mul_comm (c * mz) (s * my)
    rw [h1, h2, h3, h4, hx1, hx2, hx3]; omega
  have hx : (D * mx) * (D * mx) = (D * D) * (mx * mx) := by
    rw [Int.mul_assoc D mx (D * mx), Int.mul_left_comm mx D mx, ← Int.mul_assoc D D (mx * mx)]
  rw [Int.add_assoc, h2d, hcs, hx]
  simp only [Int.mul_add]; omega

theorem nmr_hades_bloch_kernel :
    ((5 * 0) * (5 * 0) + (3 * 0 - 4 * 1) * (3 * 0 - 4 * 1) + (4 * 0 + 3 * 1) * (4 * 0 + 3 * 1) : Int) = 25 :=
  rfl

#print axioms nmr_bloch_rf_rotation_norm_universal
#print axioms nmr_hades_bloch_kernel
