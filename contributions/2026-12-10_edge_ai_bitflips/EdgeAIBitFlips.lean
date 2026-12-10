/-
EdgeAIBitFlips — Formal verification of edge AI fault tolerance & quantization
identities: exact 2-tensor memory vs tensor sensitivity covariance identity
2*(t1*s1 + t2*s2) - (t1 + t2)*(s1 + s2) = (t1 - t2)*(s1 - s2) eq:cov,
cleared beta-weighted split inequality when s_b <= s_W and 1 <= 2*beta
eq:split, accuracy conservation, and 2^k bit-width quantization margin eq:kstar
(arXiv:2612.09186).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace EdgeAIBitFlips

theorem mem_ten_cov_two_tensors (t1 t2 s1 s2 : Int) :
    2 * (t1 * s1 + t2 * s2) - (t1 + t2) * (s1 + s2) =
      (t1 - t2) * (s1 - s2) := by
  have h2 : (2 : Int) * (t1 * s1 + t2 * s2) =
      (t1 * s1 + t2 * s2) + (t1 * s1 + t2 * s2) := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  simp only [Int.neg_add, Int.neg_neg]
  have hL : t1 * s1 + t2 * s2 + (t1 * s1 + t2 * s2) +
      (-(t1 * s1) + -(t2 * s1) + (-(t1 * s2) + -(t2 * s2))) =
      t1 * s1 + -(t2 * s1) + (-(t1 * s2) + t2 * s2) +
      ((t1 * s1 + -(t1 * s1)) + (t2 * s2 + -(t2 * s2))) := by ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem mem_exceeds_ten_when_cov_pos (t1 t2 s1 s2 : Int)
    (ht : t2 ≤ t1) (hs : s2 ≤ s1) :
    (t1 + t2) * (s1 + s2) ≤ 2 * (t1 * s1 + t2 * s2) := by
  have hprod : 0 ≤ (t1 - t2) * (s1 - s2) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le ht) (Int.sub_nonneg_of_le hs)
  rw [← mem_ten_cov_two_tensors t1 t2 s1 s2] at hprod
  exact Int.le_of_sub_nonneg hprod

theorem smem_le_sten_split_cleared (den b sw sb : Int)
    (hb : den ≤ 2 * b) (hswb : sb ≤ sw) :
    2 * ((den - b) * sw + b * sb) ≤ den * (sw + sb) := by
  have hdiff : 0 ≤ (2 * b - den) * (sw - sb) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hb) (Int.sub_nonneg_of_le hswb)
  have hid : den * (sw + sb) - 2 * ((den - b) * sw + b * sb) =
      (2 * b - den) * (sw - sb) := by
    have h2 : (2 : Int) * ((den - b) * sw + b * sb) =
        ((den - b) * sw + b * sb) + ((den - b) * sw + b * sb) := by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    have h2b : (2 : Int) * b = b + b := by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h2, h2b]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
    simp only [Int.neg_add, Int.neg_neg]
    have hL : den * sw + den * sb +
        (-(den * sw) + b * sw + -(b * sb) + (-(den * sw) + b * sw + -(b * sb))) =
        b * sw + -(b * sb) + (b * sw + -(b * sb)) + (-(den * sw) + den * sb) +
        (den * sw + -(den * sw)) := by ac_rfl
    rw [hL, Int.add_right_neg, Int.add_zero]
    ac_rfl
  rw [← hid] at hdiff
  exact Int.le_of_sub_nonneg hdiff

theorem accuracy_bounded_by_one (correct total : Nat) (h : correct ≤ total) :
    correct * 1 ≤ total := by rw [Nat.mul_one]; exact h

theorem bitflip_kstar_monotone (p1 p2 si sw rhs : Nat)
    (hp : p1 ≤ p2) (h : rhs ≤ p1 * si * sw) :
    rhs ≤ p2 * si * sw := by
  have hm := Nat.mul_le_mul_right sw (Nat.mul_le_mul_right si hp)
  exact Nat.le_trans h hm

theorem fault_subset_monotone (hit sub total : Nat) (h1 : hit ≤ sub) (h2 : sub ≤ total) :
    hit ≤ total := Nat.le_trans h1 h2

theorem memory_size_sum_pos (t1 t2 : Nat) (h1 : 0 < t1) :
    0 < t1 + t2 := Nat.add_pos_left h1 t2

theorem delta_accuracy_threshold (d : Int) (h : 5 < d) : 0 < d - 5 :=
  Int.sub_pos_of_lt h

theorem split_weight_complement (beta den : Int) (h : beta ≤ den) :
    0 ≤ den - beta := Int.sub_nonneg_of_le h

theorem quantization_int8_range : (2 : Nat) ^ 8 = 256 ∧ 255 ≤ 256 := by decide

theorem fault_injection_nonneg (f : Nat) : 0 ≤ f := Nat.zero_le f

theorem bitwidth_doubling (k : Nat) : 2 * k = k + k := by
  have : (2 : Nat) = 1 + 1 := rfl; rw [this, Nat.add_mul, Nat.one_mul]

theorem sensitivity_convex_avg_upper (sw sb M : Int) (h1 : sw ≤ M) (h2 : sb ≤ M) :
    sw + sb ≤ 2 * M := by
  have h2m : (2 : Int) * M = M + M := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2m]
  exact Int.add_le_add h1 h2

theorem sigma_product_pos (si sw : Int) (h1 : 0 < si) (h2 : 0 < sw) :
    0 < si * sw := Int.mul_pos h1 h2

theorem bit_position_monotone (b : Nat) : b ≤ b + 1 := Nat.le_succ b

theorem tensor_count_pos (L : Nat) : 0 < L + 1 := Nat.succ_pos L

theorem cov_witness_2tensor :
    2 * ((64 : Int) * 5 + 256 * 15) - (64 + 256) * (5 + 15) = (64 - 256) * (5 - 15) := rfl

theorem smem_split_witness :
    2 * ((10 - 8 : Int) * 12 + 8 * 2) ≤ 10 * (12 + 2) := by decide

theorem kstar_255_witness :
    (255 : Nat) ≤ 256 * 1 := by decide

theorem accuracy_drop_witness :
    (95 : Nat) ≤ 100 ∧ 100 - 95 = 5 := by decide

end EdgeAIBitFlips
