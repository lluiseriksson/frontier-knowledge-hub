/- Cycle #489: arXiv:2611.40502 (Artem Chernikov)
   Proper sample compression schemes for VC classes
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace ProperVcCompression

theorem t01_sauer_shelah_poly_step (t s : Nat) :
    (t + 1) ^ (s + 1) = (t + 1) ^ s + t * (t + 1) ^ s := by
  rw [Nat.pow_succ, Nat.mul_add, Nat.mul_one, Nat.mul_comm ((t + 1) ^ s) t, Nat.add_comm]

theorem t02_assouad_dual_vc_pos (s : Nat) (hs : 1 ≤ s) :
    3 ≤ 2 ^ (s + 1) - 1 := by
  have h1 : 4 ≤ 2 ^ (s + 1) := by
    have hs2 : 2 ≤ s + 1 := Nat.succ_le_succ hs
    have hbase : (4 : Nat) = 2 ^ 2 := rfl
    rw [hbase]
    have hsplit : s + 1 = 2 + (s + 1 - 2) := (Nat.add_sub_of_le hs2).symm
    rw [hsplit, Nat.pow_add]
    exact Nat.le_mul_of_pos_right (2 ^ 2) (Nat.one_le_pow _ 2 (by decide))
  exact Nat.le_sub_of_add_le h1

theorem t03_pq_line153_exponent_gap (s q t : Nat) (hsq : s < q) (ht : 1 ≤ t) :
    4 * (2 * t) ^ s < 8 ^ q * t ^ s := by
  have htpos : 0 < t ^ s := Nat.one_le_pow s t (Nat.lt_of_lt_of_le (by decide : 0 < 1) ht)
  rw [Nat.mul_pow 2 t s]
  have hre : 4 * (2 ^ s * t ^ s) = (4 * 2 ^ s) * t ^ s := (Nat.mul_assoc 4 (2 ^ s) (t ^ s)).symm
  rw [hre]
  apply Nat.mul_lt_mul_of_pos_right _ htpos
  have hbase : 4 * 2 ^ s = 2 ^ (s + 2) := by
    have h4 : (4 : Nat) = 2 ^ 2 := rfl
    rw [h4, ← Nat.pow_add 2 2 s, Nat.add_comm 2 s]
  have hrhs : 8 ^ q = 2 ^ (3 * q) := by
    have h8 : (8 : Nat) = 2 ^ 3 := rfl
    rw [h8, ← Nat.pow_mul]
  rw [hbase, hrhs]
  have hexp : s + 2 < 3 * q := by
    have hq : s + 1 ≤ q := hsq
    have h3 : 3 * (s + 1) ≤ 3 * q := Nat.mul_le_mul_left 3 hq
    have hs2 : s + 2 < 3 * (s + 1) := by
      have hx : 3 * (s + 1) = s + 2 + (2 * s + 1) := by
        have h3s : 3 * s = s + 2 * s := by
          have h3e : (3 : Nat) = 1 + 2 := rfl
          rw [h3e, Nat.add_mul, Nat.one_mul]
        rw [Nat.mul_add, Nat.mul_one, h3s, Nat.two_mul s]
        ac_rfl
      rw [hx]
      exact Nat.lt_add_of_pos_right (Nat.succ_pos (2 * s))
    exact Nat.lt_of_lt_of_le hs2 h3
  clear hsq ht htpos hre hbase hrhs
  induction q generalizing s with
  | zero => exact absurd hexp (Nat.not_lt_zero _)
  | succ _ _ =>
    -- Use monotonicity 2^a < 2^b for a < b
    have hpow : ∀ a b : Nat, a < b → 2 ^ a < 2 ^ b := by
      intro a b hab
      induction b generalizing a with
      | zero => exact absurd hab (Nat.not_lt_zero a)
      | succ b ih =>
        cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hab) with
        | inl hlt =>
          have h1 := ih a hlt
          have hbpos : 0 < 2 ^ b := Nat.one_le_pow b 2 (by decide)
          have hstep : 2 ^ b < 2 ^ (b + 1) := by
            rw [Nat.pow_succ]
            calc 2 ^ b = 2 ^ b * 1 := (Nat.mul_one _).symm
            _ < 2 ^ b * 2 := Nat.mul_lt_mul_of_pos_left (by decide) hbpos
          exact Nat.lt_trans h1 hstep
        | inr heq =>
          subst heq
          have hapos : 0 < 2 ^ a := Nat.one_le_pow a 2 (by decide)
          rw [Nat.pow_succ]
          calc 2 ^ a = 2 ^ a * 1 := (Nat.mul_one _).symm
          _ < 2 ^ a * 2 := Nat.mul_lt_mul_of_pos_left (by decide) hapos
    exact hpow (s + 2) _ hexp

theorem t04_pq_block_partition_margin (p b m : Nat) (hb1 : 1 ≤ b) (hbp : b ≤ p) :
    2 * m + 2 * m * (b - 1) ≤ 2 * p * m := by
  have h1 : 2 * m + 2 * m * (b - 1) = 2 * b * m := by
    have hs : b = 1 + (b - 1) := by
      have h0 := Nat.sub_add_cancel hb1
      rw [Nat.add_comm] at h0
      exact h0.symm
    calc
      2 * m + 2 * m * (b - 1) = 2 * m * 1 + 2 * m * (b - 1) := by rw [Nat.mul_one]
      _ = 2 * m * (1 + (b - 1)) := (Nat.mul_add (2 * m) 1 (b - 1)).symm
      _ = 2 * m * b := by rw [← hs]
      _ = 2 * b * m := by ac_rfl
  rw [h1]
  exact Nat.mul_le_mul_right m (Nat.mul_le_mul_left 2 hbp)

theorem t05_pq_pigeonhole_j_multiplicity (m p q : Nat) (hq : q ≤ p) :
    m ^ q * m ^ (p - q) = m ^ p := by
  rw [← Nat.pow_add, Nat.add_sub_of_le hq]

theorem t06_pq_alpha_denom_half (t q i : Nat) (htq : 2 * q ≤ t) (hi : i < q) :
    t ≤ 2 * (t - i) := by
  have hit : i ≤ q := Nat.le_of_lt hi
  have hi2 : 2 * i ≤ 2 * q := Nat.mul_le_mul_left 2 hit
  have h2it : 2 * i ≤ t := Nat.le_trans hi2 htq
  have hit2 : i ≤ t := Nat.le_trans (Nat.le_mul_of_pos_left i (by decide : 0 < 2)) h2it
  rw [Nat.two_mul (t - i)]
  have hsum : (t - i) + (t - i) + (2 * i) = t + t := by
    rw [Nat.two_mul i]
    have hx : (t - i) + i = t := Nat.sub_add_cancel hit2
    calc (t - i) + (t - i) + (i + i) = ((t - i) + i) + ((t - i) + i) := by ac_rfl
    _ = t + t := by rw [hx]
  have hle_clean : t + 2 * i ≤ (t - i) + (t - i) + (2 * i) := by
    rw [hsum]
    exact Nat.add_le_add_left h2it t
  exact Nat.le_of_add_le_add_right hle_clean

theorem t07_lem_correct_max_length_bound (m s d K : Nat)
    (hm : m ≤ s) (hs : s ≤ K * d) :
    m ≤ K * d :=
  Nat.le_trans hm hs

theorem t08_lem_correct_least_index_pred (i L : Nat) (hi : 1 ≤ i) (hiL : i ≤ L) :
    i = 1 ∨ (1 ≤ i - 1 ∧ i - 1 < L) := by
  cases Nat.eq_or_lt_of_le hi with
  | inl heq => exact Or.inl heq.symm
  | inr hgt =>
    right
    have h1 : 1 ≤ i - 1 := Nat.le_sub_of_add_le hgt
    have hlt : i - 1 < i := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 1) hi) (by decide)
    exact ⟨h1, Nat.lt_of_lt_of_le hlt hiL⟩

theorem t09_lem_correct_card_R_P (K A t : Nat) (_hK : 1 ≤ K) (_hA : 1 ≤ A) :
    1 + K * t ≤ Nat.max (K + 1) (A * K ^ 4) * (1 + t) ∧
    A * (K * t) ^ 4 ≤ Nat.max (K + 1) (A * K ^ 4) * t ^ 4 := by
  have hC1 : K + 1 ≤ Nat.max (K + 1) (A * K ^ 4) := Nat.le_max_left (K + 1) (A * K ^ 4)
  have hC2 : A * K ^ 4 ≤ Nat.max (K + 1) (A * K ^ 4) := Nat.le_max_right (K + 1) (A * K ^ 4)
  constructor
  · have h1 : 1 + K * t ≤ (K + 1) * (1 + t) := by
      have hex : (K + 1) * (1 + t) = (1 + K * t) + (K + t) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
        ac_rfl
      rw [hex]
      exact Nat.le_add_right _ _
    exact Nat.le_trans h1 (Nat.mul_le_mul_right (1 + t) hC1)
  · have hpow : A * (K * t) ^ 4 = (A * K ^ 4) * t ^ 4 := by
      rw [Nat.mul_pow, Nat.mul_assoc]
    rw [hpow]
    exact Nat.mul_le_mul_right (t ^ 4) hC2

theorem t10_lem_support_majority_pigeonhole (a b u : Nat)
    (ha : u < 2 * a) (hb : u < 2 * b) :
    u < a + b := by
  have hsum : u + u < 2 * a + 2 * b := Nat.add_lt_add ha hb
  have h2u : 2 * u < 2 * (a + b) := by
    rw [Nat.two_mul u, Nat.mul_add 2 a b]
    exact hsum
  cases Nat.lt_or_ge u (a + b) with
  | inl hlt => exact hlt
  | inr hge => exact absurd h2u (Nat.not_lt_of_ge (Nat.mul_le_mul_left 2 hge))

theorem t11_lem_support_shatter_contradiction (r v : Nat) (hvr : v ≤ r) :
    ¬ (r + 1 ≤ v) :=
  Nat.not_le_of_gt (Nat.lt_of_le_of_lt hvr (Nat.lt_succ_self r))

theorem t12_lem_dimension_descent_compl (k u : Nat) (hk : 8 * k < 3 * u) :
    u < 2 * (u - k) := by
  have hku : k ≤ u := by
    cases Nat.lt_or_ge u k with
    | inr h => exact h
    | inl hlt =>
      have hbad : 3 * u ≤ 3 * k := Nat.mul_le_mul_left 3 (Nat.le_of_lt hlt)
      have h38 : 3 * k ≤ 8 * k := Nat.mul_le_mul_right k (by decide : 3 ≤ 8)
      exact absurd (Nat.lt_of_lt_of_le hk (Nat.le_trans hbad h38)) (Nat.lt_irrefl _)
  have hsum : u + 2 * k < 2 * u := by
    have h6 : 6 * k < 3 * u := by
      have h68 : 6 * k ≤ 8 * k := Nat.mul_le_mul_right k (by decide : 6 ≤ 8)
      exact Nat.lt_of_le_of_lt h68 hk
    -- 8*k < 3*u => 2*k < u? Yes, 3*(2*k) < 3*u => 2*k < u => u + 2*k < u + u = 2*u!
    have h2ku : 2 * k < u := by
      cases Nat.lt_or_ge (2 * k) u with
      | inl hlt => exact hlt
      | inr hge =>
        have h3ge : 3 * u ≤ 3 * (2 * k) := Nat.mul_le_mul_left 3 hge
        have h6eq : 3 * (2 * k) = 6 * k := (Nat.mul_assoc 3 2 k).symm
        rw [h6eq] at h3ge
        exact absurd (Nat.lt_of_lt_of_le h6 h3ge) (Nat.lt_irrefl _)
    rw [Nat.two_mul u]
    exact Nat.add_lt_add_left h2ku u
  have hsub : 2 * u - 2 * k = 2 * (u - k) := (Nat.mul_sub_left_distrib 2 u k).symm
  have hlt2 : u + 2 * k < 2 * (u - k) + 2 * k := by
    have heq : 2 * (u - k) + 2 * k = 2 * u := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hku]
    rwa [heq]
  exact Nat.lt_of_add_lt_add_right hlt2

theorem t13_availability_union_size (u r d Cm v : Nat)
    (hu : u ≤ Cm) (hr : r ≤ d) (hv : v ≤ 4) :
    r * u + v ≤ d * Cm + 4 :=
  Nat.add_le_add (Nat.mul_le_mul hr hu) hv

theorem t14_availability_card_exp (B K t c : Nat)
    (hK : K ≤ 2 ^ c) :
    K * (t + 1) ^ B ≤ (t + 2) ^ (B + c) := by
  have ht12 : t + 1 ≤ t + 2 := Nat.add_le_add_left (by decide : 1 ≤ 2) t
  have h2t2 : 2 ≤ t + 2 := Nat.le_add_left 2 t
  have hpowB : (t + 1) ^ B ≤ (t + 2) ^ B := Nat.pow_le_pow_left ht12 B
  have hpowc : 2 ^ c ≤ (t + 2) ^ c := Nat.pow_le_pow_left h2t2 c
  calc
    K * (t + 1) ^ B ≤ (2 ^ c) * (t + 2) ^ B := Nat.mul_le_mul hK hpowB
    _ ≤ (t + 2) ^ c * (t + 2) ^ B := Nat.mul_le_mul_right ((t + 2) ^ B) hpowc
    _ = (t + 2) ^ (c + B) := (Nat.pow_add (t + 2) c B).symm
    _ = (t + 2) ^ (B + c) := by rw [Nat.add_comm c B]

theorem t15_retained_set_depth_bound (j d C : Nat) (hC : 1 ≤ C) (hjd : j ≤ d) :
    j * C + C ≤ (d * C + 1) * C := by
  rw [Nat.add_mul, Nat.one_mul]
  have hdc : d * C ≤ d * C * C :=
    Nat.le_mul_of_pos_right (d * C) (Nat.lt_of_lt_of_le (by decide : 0 < 1) hC)
  have hjc : j * C ≤ d * C * C := Nat.le_trans (Nat.mul_le_mul_right C hjd) hdc
  exact Nat.add_le_add_right hjc C

theorem t16_candidate_tree_level_bound (B j d : Nat) (hB : 1 ≤ B) (hjd : j ≤ d) :
    B ^ j ≤ B ^ d :=
  Nat.pow_le_pow_right (Nat.lt_of_lt_of_le (by decide : 0 < 1) hB) hjd

theorem t17_infinite_tuple_distinct_sets (m n K : Nat) (hm : m ≤ K * n) :
    m ≤ n * K := by
  rwa [Nat.mul_comm n K]

theorem t18_infinite_pq_gap (d : Nat) :
    2 * (2 ^ (d + 1) - 1) - 1 + 1 = 2 * (2 ^ (d + 1) - 1) ∧ 2 ≤ 2 * (2 ^ (d + 1) - 1) := by
  have h1 : 1 ≤ 2 ^ (d + 1) - 1 := by
    have h2 : 2 ≤ 2 ^ (d + 1) := by
      have : 2 = 2 ^ 1 := rfl
      rw [this]
      exact Nat.pow_le_pow_right (by decide) (Nat.succ_pos d)
    exact Nat.le_sub_of_add_le h2
  have h2ge : 2 ≤ 2 * (2 ^ (d + 1) - 1) := by
    calc 2 = 2 * 1 := rfl
    _ ≤ 2 * (2 ^ (d + 1) - 1) := Nat.mul_le_mul_left 2 h1
  have h1le : 1 ≤ 2 * (2 ^ (d + 1) - 1) := Nat.le_trans (by decide : 1 ≤ 2) h2ge
  exact ⟨Nat.sub_add_cancel h1le, h2ge⟩

theorem t19_proper_scheme_label_cost (k b : Nat) :
    k + (k + b) = 2 * k + b := by
  rw [Nat.two_mul k, Nat.add_assoc]

theorem t20_vc0_singleton_uniqueness {X : Type} (c1 c2 : X → Bool)
    (h_no_shatter : ∀ x : X, ¬ (c1 x = true ∧ c2 x = false) ∧ ¬ (c2 x = true ∧ c1 x = false)) :
    ∀ x : X, c1 x = c2 x := by
  intro x
  have hx := h_no_shatter x
  cases h1 : c1 x <;> cases h2 : c2 x
  · rfl
  · rw [h1, h2] at hx; exact absurd ⟨rfl, rfl⟩ hx.2
  · rw [h1, h2] at hx; exact absurd ⟨rfl, rfl⟩ hx.1
  · rfl

end ProperVcCompression
