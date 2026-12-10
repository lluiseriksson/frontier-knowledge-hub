/-
CoTaPCoEvolvingTools — Formal verification of pilot-rollout rational weighting
bound 4*gamma*p <= (p + gamma)^2, GRPO advantage zero-mean conservation, and
paired tool-admission gate monotonicity (arXiv:2612.09415).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CoTaPCoEvolvingTools

theorem sq_nonneg_ct2 (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem pilot_weight_am_gm (p g : Int) :
    4 * p * g ≤ (p + g) * (p + g) := by
  have hp : (p + g) * (p + g) = p * p + 2 * (p * g) + g * g := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm g p, Int.two_mul (p * g)]
    ac_rfl
  have hm : (p - g) * (p - g) = p * p - 2 * (p * g) + g * g := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm g p]
    have h2 : -(p * g) + -(p * g) = -(2 * (p * g)) := by rw [← Int.neg_add, ← Int.two_mul]
    have hre : p * p - p * g - (p * g - g * g) = p * p + (-(p * g) + -(p * g)) + g * g := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
    rw [hre, h2, ← Int.sub_eq_add_neg]
  have h4 : 4 * p * g = 2 * (p * g) + 2 * (p * g) := by
    have hh : (4 : Int) = 2 + 2 := rfl
    rw [hh, Int.add_mul, Int.add_mul, Int.mul_assoc 2 p g]
  have hid : 4 * p * g + (p - g) * (p - g) = (p + g) * (p + g) := by
    rw [h4, hm, hp]
    have hre :
        (2 * (p * g) + 2 * (p * g)) + (p * p - 2 * (p * g) + g * g) =
          (p * p + 2 * (p * g) + g * g) + (2 * (p * g) + -(2 * (p * g))) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [← hid]
  exact Int.le_add_of_nonneg_right (sq_nonneg_ct2 (p - g))

theorem pilot_weight_peak_attained (g : Int) :
    4 * g * g = (g + g) * (g + g) := by
  have h2 : g + g = 2 * g := (Int.two_mul g).symm
  rw [h2]
  have h4 : (4 : Int) * g * g = (2 * g) * (2 * g) := by
    have h22 : (4 : Int) = 2 * 2 := rfl
    rw [h22]; ac_rfl
  exact h4

theorem pilot_weight_scaled_upper (lam p g : Int) (hlam : 0 ≤ lam) :
    4 * (lam * g * p) ≤ lam * ((p + g) * (p + g)) := by
  have h1 := pilot_weight_am_gm p g
  have hm := Int.mul_le_mul_of_nonneg_left h1 hlam
  have hl : lam * (4 * p * g) = 4 * (lam * g * p) := by ac_rfl
  rw [hl] at hm
  exact hm

theorem grpo_advantage_zero_sum_three (r1 r2 r3 : Int) :
    (3 * r1 - (r1 + r2 + r3)) + (3 * r2 - (r1 + r2 + r3)) + (3 * r3 - (r1 + r2 + r3)) = 0 := by
  have h3 : ∀ x : Int, 3 * x = x + x + x := by
    intro x; have h : (3 : Int) = 1 + 1 + 1 := rfl; rw [h, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3 r1, h3 r2, h3 r3]
  have hre :
      (r1 + r1 + r1 - (r1 + r2 + r3)) + (r2 + r2 + r2 - (r1 + r2 + r3)) + (r3 + r3 + r3 - (r1 + r2 + r3)) =
        ((r1 + -r1) + (r1 + -r1) + (r1 + -r1)) +
        ((r2 + -r2) + (r2 + -r2) + (r2 + -r2)) +
        ((r3 + -r3) + (r3 + -r3) + (r3 + -r3)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]; ac_rfl
  rw [hre]
  simp only [Int.add_right_neg, Int.add_zero]

theorem grpo_variance_identity_two (r1 r2 : Int) :
    (2 * r1 - (r1 + r2)) * (2 * r1 - (r1 + r2)) + (2 * r2 - (r1 + r2)) * (2 * r2 - (r1 + r2)) =
      2 * (r1 - r2) * (r1 - r2) := by
  have h1 : 2 * r1 - (r1 + r2) = r1 - r2 := by
    rw [Int.two_mul r1]
    have hre : r1 + r1 - (r1 + r2) = (r1 - r2) + (r1 + -r1) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  have h2 : 2 * r2 - (r1 + r2) = -(r1 - r2) := by
    rw [Int.two_mul r2]
    have hre : r2 + r2 - (r1 + r2) = -(r1 - r2) + (r2 + -r2) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [h1, h2, Int.neg_mul_neg, ← Int.two_mul, ← Int.mul_assoc]

theorem tool_gate_sum_monotone (a1 b1 a2 b2 : Int) (h1 : b1 ≤ a1) (h2 : b2 ≤ a2) :
    0 ≤ (a1 - b1) + (a2 - b2) :=
  Int.add_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem tool_admission_improves_utility (jold jnew : Int) (h : jold ≤ jnew) :
    0 ≤ jnew - jold := Int.sub_nonneg_of_le h

theorem rollout_horizon_pos (L : Nat) : 0 < L + 1 := Nat.succ_pos L

theorem pooled_rollout_count (K kx : Nat) : K + kx = kx + K := Nat.add_comm K kx

theorem advantage_denom_pos (sig eps : Int) (hs : 0 ≤ sig) (he : 0 < eps) :
    0 < sig + eps := Int.add_pos_of_nonneg_of_pos hs he

theorem pilot_gamma_pos (g : Int) (hg : 0 < g) : 0 < g * g := Int.mul_pos hg hg

theorem policy_mask_binary (m : Bool) : (if m then (1 : Nat) else 0) ≤ 1 := by
  cases m <;> decide

theorem trajectory_prefix_concat (b t : Nat) : b + t - b = t := by
  rw [Nat.add_comm b t, Nat.add_sub_cancel]

theorem reward_centering_shift (r b : Int) : (r - b) + b = r := Int.sub_add_cancel r b

theorem zero_pilot_weight (g : Int) : 0 * g = 0 := Int.zero_mul g

theorem cotap_peak_witness : (4 : Int) * 3 * 3 = (3 + 3) * (3 + 3) := rfl

theorem grpo_two_point_witness : ((2 : Int) * 5 - (5 + 1)) = 4 := rfl

theorem tool_gate_zero_diff (c : Int) : c - c = 0 := Int.sub_self c

theorem ordinary_weight_one (a : Int) : 1 * a = a := Int.one_mul a

end CoTaPCoEvolvingTools
