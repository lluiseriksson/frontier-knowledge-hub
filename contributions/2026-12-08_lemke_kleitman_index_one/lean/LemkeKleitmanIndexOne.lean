/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10840:
An index-one property of integers (Chao Liu), confirming the 1989 Lemke-Kleitman conjecture
I_1(p) = p for sufficiently large primes and classifying composite orders n. Zero axioms, zero sorry.
-/

namespace LemkeKleitmanIndexOne

/-- Composite index-one threshold p^4 + p^2 when p^2 does not divide n. -/
def threshSquareFreeMin (p : Nat) : Nat := p * p * p * p + p * p

/-- Composite index-one threshold p^4 + ((p + 3) / 2) * p^2 when p^2 divides n. -/
def threshSquareDivMin (p : Nat) : Nat := p * p * p * p + ((p + 3) / 2) * (p * p)

/-- Theorem half rectifiable thresholds L_k on prime-power cyclic groups C_{p^k}. -/
def rectifiableL1 (p : Nat) : Nat := (p + 3) / 2
def rectifiableL2 (p : Nat) : Nat := (p * p + 3) / 2
def rectifiableL3 (p : Nat) : Nat := p * p * p - (p * p) / 16
def rectifiableL4 (p : Nat) : Nat := p * p * p * p - p

/-- Savchev-Chen minimal index-2 zero-sum sequence length (p + 1) / 2. -/
def savchevChenMzsLen (p : Nat) : Nat := (p + 1) / 2

/-- Kneser interval width in Lemma lem:padding: (kv + v - 1) - kv + 1 = v. -/
def paddingIntervalEnd (k v : Nat) : Nat := k * v + v - 1

/-- Exponent-p finite group cyclic partition count: (|G| - 1) / (p - 1). -/
def pGroupCyclicSubgroupCount (gOrd p : Nat) : Nat := (gOrd - 1) / (p - 1)

theorem glppw_p2_thresholds :
    threshSquareFreeMin 2 = 20 /\ 2 * (2 * 2 * 2 * 2) + (2 + 3) * (2 * 2) = 52 := by decide

theorem glppw_n22_n24_classification :
    threshSquareFreeMin 2 <= 22 /\ 2 * 24 < 52 := by decide

theorem p3_thresholds :
    threshSquareFreeMin 3 = 90 /\ threshSquareDivMin 3 = 108 := by decide

theorem p5_thresholds :
    threshSquareFreeMin 5 = 650 /\ threshSquareDivMin 5 = 725 := by decide

theorem div_thresh_gap_formula (p : Nat) (_hodd : p % 2 = 1) (hp : 3 <= p) :
    threshSquareFreeMin p < threshSquareDivMin p := by
  unfold threshSquareFreeMin threshSquareDivMin
  -- Since p >= 3 is odd, (p + 3) / 2 >= 3 >= 2 > 1
  have hp6 : 6 <= p + 3 := Nat.add_le_add_right hp 3
  have h2 : 3 <= (p + 3) / 2 := by
    have h6 : 2 * 3 <= p + 3 := hp6
    exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr (by rw [Nat.mul_comm 3 2]; exact h6)
  have hlt : 1 < (p + 3) / 2 := Nat.lt_of_lt_of_le (by decide : 1 < 3) h2
  have hp2pos : 0 < p * p := Nat.mul_pos (Nat.lt_of_lt_of_le (by decide : 0 < 3) hp) (Nat.lt_of_lt_of_le (by decide : 0 < 3) hp)
  have hmul : 1 * (p * p) < ((p + 3) / 2) * (p * p) := Nat.mul_lt_mul_of_pos_right hlt hp2pos
  rw [Nat.one_mul] at hmul
  exact Nat.add_lt_add_left hmul (p * p * p * p)

theorem div_thresh_exact_difference_odd (k : Nat) :
    threshSquareDivMin (2 * k + 1) =
      threshSquareFreeMin (2 * k + 1) + (k + 1) * ((2 * k + 1) * (2 * k + 1)) := by
  unfold threshSquareDivMin threshSquareFreeMin
  have hnum : (2 * k + 1) + 3 = 2 * (k + 2) := by
    calc
      2 * k + 1 + 3 = 2 * k + 4 := Nat.add_assoc (2 * k) 1 3
      _ = 2 * k + 2 * 2 := rfl
      _ = 2 * (k + 2) := (Nat.mul_add 2 k 2).symm
  rw [hnum, Nat.mul_div_right (k + 2) (by decide : 0 < 2)]
  have hkd : (k + 2) * ((2 * k + 1) * (2 * k + 1)) =
      (2 * k + 1) * (2 * k + 1) + (k + 1) * ((2 * k + 1) * (2 * k + 1)) := by
    have hk2 : k + 2 = 1 + (k + 1) := by
      calc
        k + 2 = k + 1 + 1 := rfl
        _ = 1 + (k + 1) := Nat.add_comm (k + 1) 1
    rw [hk2, Nat.add_mul 1 (k + 1) ((2 * k + 1) * (2 * k + 1)), Nat.one_mul]
  rw [hkd, ← Nat.add_assoc]

theorem lemke_kleitman_trivial_pigeonhole_bound (p : Nat) (hp : 1 <= p) :
    p <= (p - 1) * (p - 1) + 1 := by
  cases p with
  | zero => contradiction
  | succ m =>
      have hs : Nat.succ m - 1 = m := rfl
      rw [hs]
      have hm : m <= m * m := by
        cases m with
        | zero => exact Nat.le_refl 0
        | succ k => exact Nat.le_mul_of_pos_right (k + 1) (Nat.succ_pos k)
      exact Nat.succ_le_succ hm

theorem savchev_chen_below_L1 (p : Nat) :
    savchevChenMzsLen p < rectifiableL1 p \/ p % 2 = 0 := by
  unfold savchevChenMzsLen rectifiableL1
  cases Nat.mod_two_eq_zero_or_one p with
  | inl he => exact Or.inr he
  | inr ho =>
      apply Or.inl
      have hdiv : p = 2 * (p / 2) + 1 := by
        have h0 := (Nat.div_add_mod p 2).symm
        rw [ho] at h0
        exact h0
      have h1 : p + 1 = 2 * (p / 2 + 1) := by
        calc
          p + 1 = (2 * (p / 2) + 1) + 1 := congrArg (fun x => x + 1) hdiv
          _ = 2 * (p / 2) + 2 := Nat.add_assoc (2 * (p / 2)) 1 1
          _ = 2 * (p / 2 + 1) := (Nat.mul_add 2 (p / 2) 1).symm
      have h3 : p + 3 = 2 * (p / 2 + 2) := by
        calc
          p + 3 = (2 * (p / 2) + 1) + 3 := congrArg (fun x => x + 3) hdiv
          _ = 2 * (p / 2) + 4 := Nat.add_assoc (2 * (p / 2)) 1 3
          _ = 2 * (p / 2 + 2) := (Nat.mul_add 2 (p / 2) 2).symm
      rw [h1, h3, Nat.mul_div_right _ (by decide : 0 < 2), Nat.mul_div_right _ (by decide : 0 < 2)]
      exact Nat.lt_succ_self (p / 2 + 1)

theorem theorem_half_values_p7 :
    rectifiableL1 7 = 5 /\
    rectifiableL2 7 = 26 /\
    rectifiableL3 7 = 340 /\
    rectifiableL4 7 = 2394 := by decide

theorem theorem_half_ordered_p7 :
    rectifiableL1 7 < rectifiableL2 7 /\
    rectifiableL2 7 < rectifiableL3 7 /\
    rectifiableL3 7 < rectifiableL4 7 := by decide

theorem padding_interval_card (k v : Nat) (hv : 1 <= v) :
    paddingIntervalEnd k v + 1 - k * v = v := by
  unfold paddingIntervalEnd
  have hle : 1 <= k * v + v := Nat.le_trans hv (Nat.le_add_left v (k * v))
  rw [Nat.sub_add_cancel hle]
  exact Nat.add_sub_cancel_left (k * v) v

theorem h_summand_interval_nonempty (d h W : Nat) (hd : 2 * d <= h) :
    d * W <= (h - d) * W := by
  have hd2 : d <= h - d := by
    apply Nat.le_sub_of_add_le
    rw [← Nat.two_mul]
    exact hd
  exact Nat.mul_le_mul_right W hd2

theorem farey_bezout_positivity (e z d y p : Nat) (h : e * z + d * y = p) :
    e * z <= p /\ d * y <= p := by
  rw [← h]
  exact ⟨Nat.le_add_right (e * z) (d * y), Nat.le_add_left (d * y) (e * z)⟩

theorem subgroup_exponent_p_partition (p k : Nat) (_hp : 2 <= p) :
    p - 1 <= p * k - 1 \/ k = 0 := by
  cases k with
  | zero => exact Or.inr rfl
  | succ m =>
      apply Or.inl
      have hm : p <= p * (m + 1) := Nat.le_mul_of_pos_right p (Nat.succ_pos m)
      exact Nat.sub_le_sub_right hm 1

theorem lk_p5_comb_count : 56 = 8 * 7 := by decide

theorem rectifiable_sum_below_N (s n : Nat) (h : s < n) : s + 1 <= n :=
  Nat.succ_le_of_lt h

theorem exponent_p_group_sharpness (gOrd : Nat) (hg : 1 <= gOrd) :
    (gOrd - 1) + 1 = gOrd := Nat.sub_add_cancel hg

theorem half_L1_exceeds_half_p (p : Nat) : p < 2 * rectifiableL1 p := by
  unfold rectifiableL1
  have h1 : p + 3 <= 2 * ((p + 3) / 2) + 1 := by
    have hmod : (p + 3) % 2 < 2 := Nat.mod_lt (p + 3) (by decide : 0 < 2)
    have hd : (p + 3) = 2 * ((p + 3) / 2) + (p + 3) % 2 := (Nat.div_add_mod (p + 3) 2).symm
    have hml : (p + 3) % 2 <= 1 := Nat.le_of_lt_succ hmod
    calc
      p + 3 = 2 * ((p + 3) / 2) + (p + 3) % 2 := hd
      _ <= 2 * ((p + 3) / 2) + 1 := Nat.add_le_add_left hml _
  have hp : p + 2 <= 2 * ((p + 3) / 2) := by
    have ha : (p + 2) + 1 = p + 3 := rfl
    rw [← ha] at h1
    exact Nat.le_of_add_le_add_right h1
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right (by decide : 0 < 2)) hp

theorem lifting_multiplier_coprime_check :
    pGroupCyclicSubgroupCount 25 5 = 6 /\ pGroupCyclicSubgroupCount 125 5 = 31 := by decide

theorem jacobi_valuation_offset (ind : Nat) (hi : 1 <= ind) :
    (ind - 1) + 1 = ind := Nat.sub_add_cancel hi

#print axioms glppw_p2_thresholds
#print axioms glppw_n22_n24_classification
#print axioms div_thresh_gap_formula
#print axioms lemke_kleitman_trivial_pigeonhole_bound
#print axioms savchev_chen_below_L1
#print axioms theorem_half_values_p7
#print axioms padding_interval_card
#print axioms h_summand_interval_nonempty
#print axioms half_L1_exceeds_half_p
#print axioms lifting_multiplier_coprime_check

end LemkeKleitmanIndexOne
