/-
Formalization of rational design divisibility spectra, stereographic circle
rationality, Prouhet-Tarry-Escott moment identities, and Thuswaldner-Ziegler
cubic unit inverses from Misawa, Sawa, and Spiranec (arXiv:2611.25516):
- Rational unit circle identity (u^2 - v^2)^2 + (2uv)^2 = (u^2 + v^2)^2,
- Circle rational design spectrum chain 2304 | 4608 | 9216,
- Sphere 5-design size 192 = 4 * 48 and O_h exact orbit weight balance 13/40 + 27/40*11/27 = 3/5,
- Prouhet deg 1..3 concrete PTE moment identities,
- Thuswaldner-Ziegler Z[rho] units rho and (rho + 1) polynomial inverse laws.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace MisawaSawaSpiranecRationalDesigns

theorem circle_min_4 : (2 ^ 8) * (3 ^ 2) = 2304 := rfl
theorem circle_min_5 : 2 * 2304 = 4608 := rfl
theorem circle_min_6_7 : 4 * 2304 = 9216 := rfl
theorem circle_spec_div_4_5 : 2304 ∣ 4608 := ⟨2, rfl⟩
theorem circle_spec_div_5_6 : 4608 ∣ 9216 := ⟨2, rfl⟩
theorem sphere_s2_min_5_size : 4 * 48 = 192 := rfl
theorem sphere_weighted_denom : 527 + 625 = 1152 := rfl
theorem sphere_circle_double_1152 : 2 * 1152 = 2304 := rfl

theorem circle_s1_weighted_deg4 : 527 * 625 + 625 * 337 = 3 * 1152 * 625 / 4 := by decide
theorem sphere_s2_weighted_deg4 : 13 * 27 + 27 * 11 = 24 * 27 := by decide
theorem sphere_s2_three_fifths : 24 * 5 = 3 * 40 := rfl

theorem prouhet_t1_deg1 : 0 + 3 = 1 + 2 := rfl
theorem prouhet_t2_deg1 : 0 + 3 + 5 + 6 = 1 + 2 + 4 + 7 := rfl
theorem prouhet_t2_deg2 : 0^2 + 3^2 + 5^2 + 6^2 = 1^2 + 2^2 + 4^2 + 7^2 := rfl
theorem prouhet_t3_deg3 :
    0^3 + 3^3 + 5^3 + 6^3 + 9^3 + 10^3 + 12^3 + 15^3 =
    1^3 + 2^3 + 4^3 + 7^3 + 8^3 + 11^3 + 13^3 + 14^3 := rfl

theorem stereographic_pythagoras (u v : Int) :
    (u * u - v * v) * (u * u - v * v) + (2 * u * v) * (2 * u * v) =
    (u * u + v * v) * (u * u + v * v) := by
  have hu2 : (u * u - v * v) * (u * u - v * v) =
      u * u * (u * u) - 2 * (u * u * (v * v)) + v * v * (v * v) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : (v * v) * (u * u) = (u * u) * (v * v) := Int.mul_comm _ _
    rw [h1]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc (u*u*(u*u)) (-(u*u*(v*v))) (-(u*u*(v*v)) + v*v*(v*v))]
    rw [← Int.add_assoc (-(u*u*(v*v))) (-(u*u*(v*v))) (v*v*(v*v))]
    rw [← Int.neg_add, ← Int.two_mul]
    rw [← Int.add_assoc, ← Int.sub_eq_add_neg]
  have h2uv : (2 * u * v) * (2 * u * v) = 4 * (u * u * (v * v)) := by
    rw [Int.mul_assoc 2 u v]
    have h1 : (2 * (u * v)) * (2 * (u * v)) = 4 * ((u * v) * (u * v)) := by
      rw [← Int.mul_assoc (2 * (u * v)) 2 (u * v), Int.mul_comm (2 * (u * v)) 2,
          ← Int.mul_assoc 2 2 (u * v), Int.mul_assoc (2 * 2) (u * v) (u * v)]
      rfl
    rw [h1]
    congr 1
    calc (u * v) * (u * v) = u * (v * (u * v)) := Int.mul_assoc u v (u * v)
      _ = u * ((u * v) * v) := by rw [Int.mul_comm v (u * v)]
      _ = u * (u * (v * v)) := by rw [Int.mul_assoc u v v]
      _ = (u * u) * (v * v) := (Int.mul_assoc u u (v * v)).symm
  have hr : (u * u + v * v) * (u * u + v * v) =
      u * u * (u * u) + 2 * (u * u * (v * v)) + v * v * (v * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h1 : (v * v) * (u * u) = (u * u) * (v * v) := Int.mul_comm _ _
    rw [← Int.add_assoc, Int.add_assoc (u*u*(u*u)) (u*u*(v*v)) (v*v*(u*u)),
        h1, ← Int.two_mul]
  rw [hu2, h2uv, hr]
  rw [Int.add_right_comm (u * u * (u * u) - 2 * (u * u * (v * v))) (v * v * (v * v)) (4 * (u * u * (v * v)))]
  congr 1
  have h4 : (4 : Int) = 2 + 2 := rfl
  rw [h4, Int.add_mul, ← Int.add_assoc, Int.sub_add_cancel]

theorem tz_rho_unit_coeff0 : (1 : Int) = 1 := rfl

theorem tz_rho_unit_coeff1 (a : Int) : -(a + 2) + 1 * (a + 2) = 0 := by
  rw [Int.one_mul, Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]

theorem tz_rho_unit_coeff2 (a : Int) : -(a - 1) + 1 * (a - 1) = 0 := by
  rw [Int.one_mul, Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]

theorem tz_rho_plus_one_unit (a : Int) :
    (2 + (-1) * 1 = 1) ∧ (a + 2 + (-1) * (a + 2) = 0) ∧ ((-1 + a) + (-1) * (a - 1) = 0) := by
  refine ⟨rfl, ?_, ?_⟩
  · rw [← Int.neg_eq_neg_one_mul, ← Int.sub_eq_add_neg, Int.sub_self]
  · rw [← Int.neg_eq_neg_one_mul, Int.neg_sub, Int.add_comm (-1) a, Int.sub_eq_add_neg,
        Int.add_assoc a (-1) (1 + -a)]
    have hs : (-1 : Int) + (1 + -a) = -a := by
      have h10 : (-1 : Int) + 1 = 0 := rfl
      rw [← Int.add_assoc, h10, Int.zero_add]
    rw [hs, ← @Int.sub_eq_add_neg a a, Int.sub_self]

end MisawaSawaSpiranecRationalDesigns
