namespace PrecedenceModeRepair

theorem precedence_mutual_exclusion (ti tj m : Int)
    (hm : 0 <= m) (h1 : ti < tj - m) :
    ¬ (tj < ti - m) := by
  intro h2
  have hsum := Int.add_lt_add h1 h2
  have hpos : ti + tj < ti + tj - 2 * m := by
    have eR : (tj - m) + (ti - m) = (ti + tj) - 2 * m := by
      simp only [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]
      ac_rfl
    rw [eR] at hsum
    exact hsum
  have hm2 : 0 <= 2 * m := Int.mul_nonneg (Int.le.intro 2 rfl) hm
  have hle : ti + tj - 2 * m <= ti + tj := by
    have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hm2) (ti + tj)
    rw [Int.add_zero] at ht
    simpa only [Int.sub_eq_add_neg] using ht
  exact Int.lt_irrefl (ti + tj) (Int.lt_of_lt_of_le hpos hle)

theorem precedence_irrefl (t m : Int) (hm : 0 <= m) :
    ¬ (t < t - m) := by
  intro h
  have hle : t - m <= t := by
    have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hm) t
    rw [Int.add_zero] at ht
    simpa only [Int.sub_eq_add_neg] using ht
  exact Int.lt_irrefl t (Int.lt_of_lt_of_le h hle)

theorem precedence_transitive (t1 t2 t3 m : Int)
    (hm : 0 <= m) (h12 : t1 < t2 - m) (h23 : t2 < t3 - m) :
    t1 < t3 - m := by
  have h12' : t1 < t2 := Int.lt_of_lt_of_le h12 (by
    have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hm) t2
    rw [Int.add_zero] at ht
    simpa only [Int.sub_eq_add_neg] using ht)
  exact Int.lt_trans h12' h23

theorem tie_margin_upper (ti tj m : Int) (h : ¬ (ti < tj - m)) :
    tj - m <= ti := by
  match Int.le_total (tj - m) ti with
  | Or.inl hle => exact hle
  | Or.inr hle =>
    have hnonneg : 0 <= (tj - m) - ti := Int.sub_nonneg_of_le hle
    match hdiff : (tj - m) - ti with
    | Int.ofNat 0 =>
      have h0 : (tj - m) - ti = 0 := hdiff
      rw [← Int.sub_add_cancel (tj - m) ti, h0, Int.zero_add]
      exact Int.le_refl ti
    | Int.ofNat (Nat.succ k) =>
      have hp : (0 : Int) < Int.ofNat (Nat.succ k) := by
        have h1 : (0 : Int) < 1 := Int.le.intro 0 rfl
        have hk : (1 : Int) <= Int.ofNat k + 1 := by
          have ht := Int.add_le_add_right (Int.natCast_nonneg k) 1
          rw [Int.zero_add] at ht
          exact ht
        exact Int.lt_of_lt_of_le h1 hk
      rw [← hdiff] at hp
      have hlt := Int.add_lt_add_right hp ti
      rw [Int.zero_add, Int.sub_add_cancel] at hlt
      exact False.elim (h hlt)
    | Int.negSucc k =>
      rw [hdiff] at hnonneg
      exact False.elim (by cases hnonneg)

theorem tie_margin_lower (ti tj m : Int) (h : ¬ (tj < ti - m)) :
    ti - m <= tj :=
  tie_margin_upper tj ti m h

theorem warp_anchor_step_pos (s d : Int) (hd : 0 < d) :
    s < s + d := by
  have ht := Int.add_lt_add_left hd s
  rw [Int.add_zero] at ht
  exact ht

theorem warp_anchor_monotone (t1 s1 s2 tot : Int)
    (ht : 0 <= t1) (hs : s1 <= s2) (htot : 0 <= tot) :
    (t1 * s1) <= (t1 * s2) := by
  have _guard := htot
  exact Int.mul_le_mul_of_nonneg_left hs ht

theorem warp_endpoint_exact (t1 tot : Int) :
    (t1 * tot) - (t1 * tot) = 0 :=
  Int.sub_self (t1 * tot)

theorem delta_pos_softplus_eps (sp eps : Int)
    (h1 : 0 <= sp) (h2 : 0 < eps) :
    0 < sp + eps :=
  Int.lt_of_lt_of_le h2 (by have t := Int.add_le_add_right h1 eps; rw [Int.zero_add] at t; exact t)

theorem first_entry_zone_radius (d2 r2 : Int) (h : d2 < r2) :
    0 < r2 - d2 :=
  Int.sub_pos_of_lt h

theorem candidate_pool_size_add (nExist nRepair : Int)
    (h1 : 0 <= nExist) (h2 : 0 <= nRepair) :
    0 <= nExist + nRepair :=
  Int.add_nonneg h1 h2

theorem repaired_bw_zero_when_filtered (pc oc : Int)
    (h1 : pc = 1) (h2 : oc = 1) :
    pc + oc = 2 := by
  rw [h1, h2]
  rfl

theorem score_argmax_beats_candidate (sBest sOther : Int) (h : sOther <= sBest) :
    0 <= sBest - sOther :=
  Int.sub_nonneg_of_le h

theorem time_horizon_step_count (t : Int) (ht : 1 <= t) :
    0 <= t - 1 :=
  Int.sub_nonneg_of_le ht

theorem occlusion_margin_nonneg (m : Int) (h : 0 <= m) :
    0 <= m + 0 := by
  rw [Int.add_zero]
  exact h

theorem displacement_bound_add (dx dy : Int) (hx : 0 <= dx) (hy : 0 <= dy) :
    0 <= dx + dy :=
  Int.add_nonneg hx hy

theorem conflict_symmetry_exchange (c12 c21 : Int) (h : c12 = c21) :
    c12 - c21 = 0 := by
  rw [h, Int.sub_self]

theorem precedence_tie_band_width (m : Int) :
    m + m = 2 * m := by
  rw [Int.two_mul]

theorem min_entry_time_le_any (tMin tAny : Int) (h : tMin <= tAny) :
    0 <= tAny - tMin :=
  Int.sub_nonneg_of_le h

theorem zero_margin_strict_total_tie (t : Int) :
    t - 0 = t :=
  Int.sub_zero t

end PrecedenceModeRepair
