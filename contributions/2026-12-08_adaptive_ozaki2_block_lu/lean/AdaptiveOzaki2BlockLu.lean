namespace AdaptiveOzaki2BlockLu

def bitGapMax : Nat := 3

def modulusGapMax : Nat := 1

def crtPool4Prod : Nat := 3 * 5 * 7 * 11

def crtPool5Prod : Nat := 5 * 7 * 11 * 13 * 17

theorem crt_pool4_eq : crtPool4Prod = 1155 := by rfl

theorem crt_pool5_eq : crtPool5Prod = 85085 := by rfl

theorem crt_pool4_range_gt_200 : 2 * 500 < crtPool4Prod := by decide

theorem crt_pool5_range_gt_40000 : 2 * 40000 < crtPool5Prod := by decide

theorem oz2_bit_gap_case_le (ma mb mmax : Nat)
    (_hle : ma ≤ mb) (hhi : mb ≤ mmax - 1) (hlo : ma ≤ mmax - 2) (hm : 2 ≤ mmax) :
    ma + 2 ≤ mmax ∧ mb + 1 ≤ mmax := by
  constructor
  · have htmp := Nat.add_le_add_right hlo 2
    rw [Nat.sub_add_cancel hm] at htmp
    exact htmp
  · have hm1 : 1 ≤ mmax := Nat.le_trans (by decide : 1 ≤ 2) hm
    have htmp := Nat.add_le_add_right hhi 1
    rw [Nat.sub_add_cancel hm1] at htmp
    exact htmp

theorem oz2_bit_gap_sum_3 (ma mb : Nat) :
    (ma + 2 + (mb + 1)) - (ma + mb) = bitGapMax := by
  unfold bitGapMax
  rw [Nat.add_assoc ma 2 (mb + 1), Nat.add_comm 2 (mb + 1), Nat.add_assoc mb 1 2]
  rw [← Nat.add_assoc ma mb (1 + 2), Nat.add_comm (ma + mb) (1 + 2), Nat.add_sub_cancel]

theorem oz2_bit_gap_case_gt (ma mb mmax : Nat)
    (_hgt : mb < ma) (hhi : ma ≤ mmax - 1) (hlo : mb ≤ mmax - 2) (hm : 2 ≤ mmax) :
    ma + 1 ≤ mmax ∧ mb + 2 ≤ mmax := by
  constructor
  · have hm1 : 1 ≤ mmax := Nat.le_trans (by decide : 1 ≤ 2) hm
    have htmp := Nat.add_le_add_right hhi 1
    rw [Nat.sub_add_cancel hm1] at htmp
    exact htmp
  · have htmp := Nat.add_le_add_right hlo 2
    rw [Nat.sub_add_cancel hm] at htmp
    exact htmp

theorem extra_modulus_bit_capacity : (2 : Nat) ^ 3 = 8 := by rfl

theorem modulus_count_gap_bound : modulusGapMax = 1 := by rfl

theorem bit_gap_nonneg (ms me : Nat) (_h : me ≤ ms) :
    0 ≤ ms - me := Nat.zero_le _

theorem modulus_gap_nonneg (ns ne : Nat) (_h : ne ≤ ns) :
    0 ≤ ns - ne := Nat.zero_le _

theorem crt_modulus_coprime_3_5 : Nat.gcd 3 5 = 1 := by decide

theorem crt_modulus_coprime_7_11 : Nat.gcd 7 11 = 1 := by decide

theorem crt_modulus_coprime_13_17 : Nat.gcd 13 17 = 1 := by decide

theorem signed_lift_range_symmetric (m c : Nat) (h : 2 * c < m) :
    c < m := by
  have hc : c ≤ 2 * c := Nat.le_mul_of_pos_left c (by decide : 0 < 2)
  exact Nat.lt_of_le_of_lt hc h

theorem p8_covers_3_bits (p : Nat) (hp : 8 ≤ p) :
    2 ^ bitGapMax ≤ p := hp

theorem block_lu_gemm_min_bits (mmin ma : Nat) (_h : mmin ≤ ma) :
    0 ≤ ma - mmin := Nat.zero_le _

theorem scalar_more_restrictive (me ms : Nat) (h : me ≤ ms) :
    me ≤ ms + 3 := Nat.le_trans h (Nat.le_add_right ms 3)

theorem crt_residue_range_pos (p : Nat) (hp : 2 ≤ p) : 0 < p :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hp

theorem gemm_accum_max_sum (k a b : Nat) :
    k * (a * b) = (k * a) * b := (Nat.mul_assoc k a b).symm

end AdaptiveOzaki2BlockLu
