/-!
# BLIP Bernstein-Lifted p-ROA Verification: Partition of Unity & Convex-Hull Enclosure (arXiv:2612.03024)
Original paper: XueZhou Tang and Yufeng Li,
*BLIP: Bernstein-Lifted Iterative p-ROA Verification for Stochastic Neural Control
Systems with Nonsmooth Controllers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal degree-2 Bernstein basis partition of unity & nonnegativity on `[0, D]`:
   `(D - t)^2 + 2 * t * (D - t) + t^2 = D^2` with all three basis functions `>= 0`.
2. Universal Bernstein convex-hull sound abstraction bound: for any control
   coefficients `m <= c0, c1, c2 <= M` and `0 <= t <= D`,
   `D^2 * m <= c0*(D-t)^2 + c1*(2*t*(D-t)) + c2*t^2 <= D^2 * M`.
3. Zero-axiom `[]` `t = 2/5` degree-2 Bernstein sound enclosure kernel.
-/

theorem bernstein_deg2_partition_of_unity_universal (D t : Int)
    (ht0 : 0 ≤ t) (htD : t ≤ D) :
    0 ≤ (D - t) * (D - t) ∧
    0 ≤ 2 * (t * (D - t)) ∧
    0 ≤ t * t ∧
    (D - t) * (D - t) + 2 * (t * (D - t)) + t * t = D * D := by
  have hb0 : 0 ≤ (D - t) * (D - t) := Int.mul_nonneg (by omega) (by omega)
  have hb1 : 0 ≤ 2 * (t * (D - t)) := Int.mul_nonneg (by decide) (Int.mul_nonneg ht0 (by omega))
  have hb2 : 0 ≤ t * t := Int.mul_nonneg ht0 ht0
  have hsum : (D - t) * (D - t) + 2 * (t * (D - t)) + t * t = D * D := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have hc : D * t = t * D := Int.mul_comm D t
    rw [hc]
    omega
  exact ⟨hb0, hb1, hb2, hsum⟩

theorem bernstein_deg2_convex_hull_enclosure_universal (D t m M c0 c1 c2 : Int)
    (ht0 : 0 ≤ t) (htD : t ≤ D)
    (h0l : m ≤ c0) (h1l : m ≤ c1) (h2l : m ≤ c2)
    (h0u : c0 ≤ M) (h1u : c1 ≤ M) (h2u : c2 ≤ M) :
    D * D * m ≤ c0 * ((D - t) * (D - t)) + c1 * (2 * (t * (D - t))) + c2 * (t * t) ∧
    c0 * ((D - t) * (D - t)) + c1 * (2 * (t * (D - t))) + c2 * (t * t) ≤ D * D * M := by
  have hpart := bernstein_deg2_partition_of_unity_universal D t ht0 htD
  have hb0 := hpart.1
  have hb1 := hpart.2.1
  have hb2 := hpart.2.2.1
  have hsum := hpart.2.2.2
  have l0 := Int.mul_le_mul_of_nonneg_right h0l hb0
  have l1 := Int.mul_le_mul_of_nonneg_right h1l hb1
  have l2 := Int.mul_le_mul_of_nonneg_right h2l hb2
  have u0 := Int.mul_le_mul_of_nonneg_right h0u hb0
  have u1 := Int.mul_le_mul_of_nonneg_right h1u hb1
  have u2 := Int.mul_le_mul_of_nonneg_right h2u hb2
  have hLm : D * D * m = m * ((D - t) * (D - t)) + m * (2 * (t * (D - t))) + m * (t * t) := by
    rw [← hsum, Int.mul_comm, Int.mul_add, Int.mul_add]
  have hUM : D * D * M = M * ((D - t) * (D - t)) + M * (2 * (t * (D - t))) + M * (t * t) := by
    rw [← hsum, Int.mul_comm, Int.mul_add, Int.mul_add]
  rw [hLm, hUM]
  exact ⟨by omega, by omega⟩

theorem blip_bernstein_enclosure_kernel :
    ((5 - 2 : Int) * (5 - 2) + 2 * (2 * (5 - 2)) + 2 * 2 = 5 * 5) ∧
    ((5 * 5 : Int) * (-1) ≤ 3 * 9 + (-1) * 12 + 5 * 4) :=
  ⟨rfl, by decide⟩

#print axioms bernstein_deg2_partition_of_unity_universal
#print axioms bernstein_deg2_convex_hull_enclosure_universal
#print axioms blip_bernstein_enclosure_kernel
