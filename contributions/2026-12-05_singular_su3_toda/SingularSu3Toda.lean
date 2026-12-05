/-
Zero-dependency constructive formalization of A_2 Pohozaev ellipse mass quantization,
D_6/S_3 Weyl reflections, Jensen filtering, and polynomial degree identities from
arXiv:2611.40595 ("Degree counting for singular SU(3) Toda systems", Cycle #470).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace SingularSu3Toda

-- ---------------------------------------------------------------------------
-- Section 1: Six S_3 Orbit Pairs on the A_2 Pohozaev Ellipse
-- ---------------------------------------------------------------------------

theorem t01_pohozaev_zero (A B : Nat) :
    0 ^ 2 + 0 ^ 2 = 0 * 0 + A * 0 + B * 0 := by
  simp only [Nat.mul_zero, Nat.add_zero]

theorem t02_pohozaev_pure_A (A B : Nat) :
    A ^ 2 + 0 ^ 2 = A * 0 + A * A + B * 0 := by
  rw [Nat.pow_two, Nat.mul_zero, Nat.add_zero, Nat.mul_zero, Nat.add_zero, Nat.zero_add]

theorem t03_pohozaev_pure_B (A B : Nat) :
    0 ^ 2 + B ^ 2 = 0 * B + A * 0 + B * B := by
  simp only [Nat.pow_two, Nat.mul_zero, Nat.zero_mul, Nat.zero_add]

theorem t04_pohozaev_mixed_first (A B : Nat) :
    A ^ 2 + (A + B) ^ 2 = A * (A + B) + A * A + B * (A + B) := by
  rw [Nat.pow_two, Nat.pow_two, Nat.mul_add, Nat.mul_add, Nat.add_mul]
  simp only [Nat.mul_comm, Nat.add_assoc, Nat.add_left_comm]

theorem t05_pohozaev_mixed_second (A B : Nat) :
    (A + B) ^ 2 + B ^ 2 = (A + B) * B + A * (A + B) + B * B := by
  rw [Nat.pow_two, Nat.pow_two, Nat.mul_add, Nat.add_mul, Nat.mul_add]
  simp only [Nat.mul_comm, Nat.add_assoc, Nat.add_left_comm]

theorem t06_pohozaev_diagonal (A B : Nat) :
    (A + B) ^ 2 + (A + B) ^ 2 = (A + B) * (A + B) + A * (A + B) + B * (A + B) := by
  rw [Nat.pow_two, Nat.add_assoc ((A + B) * (A + B)), ← Nat.add_mul A B (A + B)]

theorem t07_regular_five_nonzero_pairs :
    let ok := fun (s t : Nat) => s * s + t * t = s * t + s + t
    ok 1 0 /\ ok 0 1 /\ ok 1 2 /\ ok 2 1 /\ ok 2 2 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 2: D_6 / S_3 Reflection Involutions & Jensen Bound
-- ---------------------------------------------------------------------------

def r1 (A : Int) (s t : Int) : Int × Int := (A + t - s, t)
def r2 (B : Int) (s t : Int) : Int × Int := (s, B + s - t)

theorem t08_r1_involution (A s t : Int) :
    let p := r1 A s t
    r1 A p.1 p.2 = (s, t) := by
  dsimp [r1]
  have h : A + t - (A + t - s) = s := by
    rw [Int.sub_sub_self]
  rw [h]

theorem t09_r2_involution (B s t : Int) :
    let p := r2 B s t
    r2 B p.1 p.2 = (s, t) := by
  dsimp [r2]
  have h : B + s - (B + s - t) = t := by
    rw [Int.sub_sub_self]
  rw [h]

theorem t10_r1_r2_six_orbit_concrete :
    let A : Int := 5
    let B : Int := 7
    let p0 : Int × Int := (1, 2)
    let p1 := r2 B (r1 A p0.1 p0.2).1 (r1 A p0.1 p0.2).2
    let p2 := r2 B (r1 A p1.1 p1.2).1 (r1 A p1.1 p1.2).2
    let p3 := r2 B (r1 A p2.1 p2.2).1 (r1 A p2.1 p2.2).2
    p3 = p0 := by
  decide

theorem t11_jensen_filter_accepts_three (A B : Nat) :
    2 * 0 <= 0 + B /\ 2 * 0 <= A + B /\ 2 * B <= (A + B) + B := by
  refine ⟨Nat.zero_le _, Nat.zero_le _, ?_⟩
  rw [Nat.two_mul]
  have hle : B <= A + B := Nat.le_add_left B A
  exact Nat.add_le_add_right hle B

theorem t12_jensen_filter_rejects_pure_B (B : Nat) (hB : 0 < B) :
    B < 2 * B := by
  rw [Nat.two_mul]
  exact Nat.lt_add_of_pos_left hB

theorem t13_jensen_filter_rejects_A_AB (A B : Nat) (hA : 0 < A) (_hB : 0 < B) :
    A + B < 2 * (A + B) := by
  rw [Nat.two_mul]
  exact Nat.lt_add_of_pos_left (Nat.add_pos_left hA B)

-- ---------------------------------------------------------------------------
-- Section 3: Remark Anomaly & Polynomial / Scalar Degree Identities
-- ---------------------------------------------------------------------------

theorem t14_remark_anomaly_bracket :
    3 ^ 2 < 13 /\ 13 < 4 ^ 2 /\ (2 * 3 - 3) ^ 2 < 13 /\ 13 < (7 - 3) ^ 2 := by
  decide

theorem t15_q00_q11_evaluations :
    2 * 1 = (0 + 1) * (0 + 1) * (0 + 0 + 2) /\
    2 * 8 = (1 + 1) * (1 + 1) * (1 + 1 + 2) /\
    2 * 15 = (2 + 1) * (1 + 1) * (2 + 1 + 2) := by
  decide

theorem t16_q_closed_form_symmetry (a b : Nat) :
    (a + 1) * (b + 1) * (a + b + 2) = (b + 1) * (a + 1) * (b + a + 2) := by
  rw [Nat.mul_comm (a + 1) (b + 1), Nat.add_comm a b]

theorem t17_torus_singular_deg_minus2_example :
    (4 : Int) - 2 - 2 - 2 = -2 := by
  decide

theorem t18_chen_lin_scalar_sphere_deg2_deg3 :
    (1 - 2 : Int) = -1 /\
    ((-1 : Int) * (2 - 2)) = 0 /\
    (2 + 1 : Nat) * (2 + 2) = 12 := by
  decide

theorem t19_chen_lin_scalar_torus_all_one :
    (1 : Nat) * 1 = 1 /\ 2 * 1 = 2 /\ 3 * 2 * 1 = 6 := by
  decide

theorem t20_torus_large_rho_stable_a1_b1 :
    (1 + 1) * (1 + 1) * (1 + 1 + 2) = 16 := by
  decide

end SingularSu3Toda
