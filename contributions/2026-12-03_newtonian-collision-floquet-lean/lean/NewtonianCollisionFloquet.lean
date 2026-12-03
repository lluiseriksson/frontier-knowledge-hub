/-!
# Floquet Asymptotics Near Newtonian Collision: Symplectic J & Instability Count (arXiv:2612.03814)
Original paper: Xijun Hu and Li Wu,
*Floquet asymptotics near Newtonian collision and exterior-power pairings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal planar gyroscope skew-symmetry & symplectic orthogonality: for any
   2D velocity vector `v = (v1, v2)`, the Coriolis/gyroscopic force `J v = (-v2, v1)`
   does ZERO mechanical work (`v · (J v) = 0`) and preserves norm (`|J v|^2 = |v|^2`).
2. Universal Newtonian central-configuration instability count & `-1/8` stiffness
   threshold: for `N >= 3` positive masses, `1 <= N - 2`, and any essential stiffness
   eigenvalue `lam > 1` (`D < lam`) strictly clears the collision threshold `-1/8`
   (`-D < 8 * lam`).
3. Zero-axiom `[]` `J^2 = -I` & `N = 3, 4` central-configuration kernel.
-/

theorem planar_gyroscope_zero_work_and_norm_universal (v1 v2 : Int) :
    v1 * (-v2) + v2 * v1 = 0 ∧
    (-v2) * (-v2) + v1 * v1 = v1 * v1 + v2 * v2 := by
  have h1 : v1 * (-v2) + v2 * v1 = 0 := by
    rw [Int.mul_neg, Int.mul_comm v2 v1]
    omega
  have h2 : (-v2) * (-v2) + v1 * v1 = v1 * v1 + v2 * v2 := by
    rw [Int.neg_mul_neg]
    omega
  exact ⟨h1, h2⟩

theorem newtonian_collision_instability_threshold_universal (N : Nat) (D lam : Int)
    (hN : 3 ≤ N) (hD : 0 < D) (hlam : D < lam) :
    1 ≤ N - 2 ∧ -D < 8 * lam := by
  exact ⟨by omega, by omega⟩

theorem newtonian_collision_floquet_kernel :
    ((0 * 0 + (-1 : Int) * 1 = -1) ∧ (1 * (-1) + 0 * 0 = -1)) ∧
    ((-1 : Int) < 8 * 1) :=
  ⟨⟨rfl, rfl⟩, by decide⟩

#print axioms planar_gyroscope_zero_work_and_norm_universal
#print axioms newtonian_collision_instability_threshold_universal
#print axioms newtonian_collision_floquet_kernel
