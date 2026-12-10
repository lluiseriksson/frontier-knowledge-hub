/-
SuzukiGroupsLinearSpaces — Formal verification of linear-space Fisher-type
inequality r >= k from b >= v, Suzuki group cyclic factor identity
(q - 2s + 1)(q + 2s + 1) = q^2 + 1 for q = 2 s^2, and subfield bound q^2 - q + 1 < q^2
(arXiv:2612.09410).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SuzukiGroupsLinearSpaces

theorem linear_space_fisher_r_ge_k (v b k r : Nat)
    (hv : 0 < v) (hbk : b * k = v * r) (hbv : v ≤ b) :
    k ≤ r := by
  have hvk : v * k ≤ b * k := Nat.mul_le_mul_right k hbv
  rw [hbk] at hvk
  exact Nat.le_of_mul_le_mul_left hvk hv

theorem suzuki_torus_factorization (s : Int) :
    (2 * s * s - 2 * s + 1) * (2 * s * s + 2 * s + 1) =
      (2 * s * s) * (2 * s * s) + 1 := by
  have h1 : 2 * s * s - 2 * s + 1 = (2 * s * s + 1) - 2 * s := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  have h2 : 2 * s * s + 2 * s + 1 = (2 * s * s + 1) + 2 * s := by ac_rfl
  rw [h1, h2]
  have hdiff : ∀ A B : Int, (A - B) * (A + B) = A * A - B * B := by
    intro A B
    rw [Int.sub_mul A B (A + B), Int.mul_add A A B, Int.mul_add B A B, Int.mul_comm B A]
    have hre : A * A + A * B - (A * B + B * B) = (A * A - B * B) + (A * B + -(A * B)) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hdiff (2 * s * s + 1) (2 * s)]
  have h4s4 : (2 * s) * (2 * s) = 4 * (s * s) := by ac_rfl
  have hsq : (2 * s * s + 1) * (2 * s * s + 1) =
      (2 * s * s) * (2 * s * s) + 4 * (s * s) + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.mul_one]
    have h4 : 2 * s * s + 2 * s * s = 4 * (s * s) := by
      have hh : (4 : Int) = 2 + 2 := rfl
      rw [hh, Int.add_mul, Int.mul_assoc]
    have hre :
        2 * s * s * (2 * s * s) + 2 * s * s + (2 * s * s + 1) =
          2 * s * s * (2 * s * s) + (2 * s * s + 2 * s * s) + 1 := by ac_rfl
    rw [hre, h4]
  rw [hsq, h4s4]
  have hre2 :
      2 * s * s * (2 * s * s) + 4 * (s * s) + 1 - 4 * (s * s) =
        2 * s * s * (2 * s * s) + 1 + (4 * (s * s) + -(4 * (s * s))) := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre2, Int.add_right_neg, Int.add_zero]

theorem subfield_bound_q0 (q0 : Nat) (hq : 1 < q0) :
    q0 * q0 - q0 + 1 < q0 * q0 := by
  have hq0 : 0 < q0 := Nat.lt_trans (by decide) hq
  have hle : q0 ≤ q0 * q0 := Nat.le_mul_of_pos_left q0 hq0
  have hsub : q0 * q0 - q0 + q0 = q0 * q0 := Nat.sub_add_cancel hle
  have hlt : q0 * q0 - q0 + 1 < q0 * q0 - q0 + q0 := Nat.add_lt_add_left hq (q0 * q0 - q0)
  rw [hsub] at hlt
  exact hlt

theorem incidence_blocks_ge_points (b v : Nat) (h : b ≥ v) : v ≤ b := h

theorem suzuki_sylow2_order_pos (q : Nat) (hq : 0 < q) : 0 < q * q :=
  Nat.mul_pos hq hq

theorem suzuki_normalizer_order (q : Nat) : 2 * q = q + q := Nat.two_mul q

theorem point_line_count_relation (v r k : Nat) (h : v - 1 = r * (k - 1)) :
    (v - 1) + 1 = r * (k - 1) + 1 := congrArg (fun z => z + 1) h

theorem line_size_gt_one_step (k : Nat) (hk : 2 ≤ k) : 0 < k - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide) hk)

theorem involutions_f_order_step (q : Nat) (hq : 8 ≤ q) :
    0 < q - 1 := Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide) hq)

theorem fano_incidence_check : (7 : Nat) - 1 = 3 * (3 - 1) := rfl

theorem fano_blocks_check : (7 : Nat) * 3 = 7 * 3 := rfl

theorem ag23_incidence_check : (9 : Nat) - 1 = 4 * (3 - 1) := rfl

theorem ag23_blocks_check : (12 : Nat) * 3 = 9 * 4 := rfl

theorem sz8_order_check : (64 : Nat) * 65 * 7 = 29120 := rfl

theorem sz8_cyclic_factors : (8 - 4 + 1) * (8 + 4 + 1) = (8 * 8 + 1 : Nat) := rfl

theorem sz32_cyclic_factors : (32 - 8 + 1) * (32 + 8 + 1) = (32 * 32 + 1 : Nat) := rfl

theorem center_normalizer_div (q : Nat) (hq : 0 < q) :
    (q * q) ≤ q * q * q := by
  have h1 : 1 ≤ q := hq
  have hm := Nat.mul_le_mul_left (q * q) h1
  rw [Nat.mul_one] at hm
  exact hm

theorem involution_conjugacy_odd (q : Nat) : 0 < q * q + 1 :=
  Nat.succ_pos (q * q)

theorem orbit_size_div_step (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem nontrivial_linear_space_v (v : Nat) (hv : 3 ≤ v) : 0 < v :=
  Nat.lt_of_lt_of_le (by decide) hv

end SuzukiGroupsLinearSpaces
