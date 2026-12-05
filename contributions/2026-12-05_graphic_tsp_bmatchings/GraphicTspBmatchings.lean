/- Cycle #486: arXiv:2611.13585 (Gupta-Sohrabi-Tuncel)
   Approximating graphic TSP by b-matchings
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace GraphicTspBmatchings

theorem t01_improved_ratio_89_64 :
    89 * 5 + 3 = 7 * 64 ∧ 89 * 5 < 7 * 64 ∧ 13 * 3 < 4 * 10 := by
  decide

theorem t02_dfs_star_edge_counting (n m nN nS tSum : Nat)
    (h1 : nN + nS = n - 1) (h2 : tSum + (n - 1) = m) :
    tSum + nN + nS = m := by
  rw [Nat.add_assoc tSum nN nS, h1, h2]

theorem t03_sparsity_back_edges (n m tNonroot tRoot : Nat)
    (hn : 4 ≤ n) (hm : m ≤ 2 * n - 3) (hr : 2 ≤ tRoot)
    (hcount : tNonroot + tRoot + (n - 1) = m) :
    tNonroot ≤ n - 4 := by
  have hsplit : n = (n - 4) + 4 := (Nat.sub_add_cancel hn).symm
  generalize n - 4 = d at hsplit
  subst hsplit
  have hle : tNonroot + (d + 5) ≤ (d + 4) + (d + 4) - 3 := by
    have h1 : tNonroot + (d + 5) ≤ m := by
      have hn1 : d + 4 - 1 = d + 3 := rfl
      have hsub : tNonroot + 2 + (d + 3) ≤ tNonroot + tRoot + (d + 4 - 1) := by
        rw [hn1]
        exact Nat.add_le_add_right (Nat.add_le_add_left hr tNonroot) (d + 3)
      have ha : tNonroot + (d + 5) = tNonroot + 2 + (d + 3) := by ac_rfl
      rw [ha]
      exact Nat.le_trans hsub (Nat.le_of_eq hcount)
    have h2n : 2 * (d + 4) - 3 = (d + 4) + (d + 4) - 3 := by rw [Nat.two_mul]
    exact Nat.le_trans h1 (h2n ▸ hm)
  have hrhs : (d + 4) + (d + 4) - 3 = d + (d + 5) := by
    have ha : (d + 4) + (d + 4) = (d + d + 5) + 3 := by ac_rfl
    rw [ha, Nat.add_sub_cancel]
    ac_rfl
  rw [hrhs] at hle
  exact Nat.le_of_add_le_add_right hle

private theorem le_or_lt_c (a b : Nat) : a ≤ b ∨ b < a := by
  cases Nat.lt_or_ge b a with
  | inl h => exact Or.inr h
  | inr h => exact Or.inl h

theorem t04_loop_projection_star_identity (k s c : Nat) (hk : 1 ≤ k) (hbound : s + c ≤ k + 1) :
    (k - 1) + (2 - Nat.min 2 (k + 1 - (s + c))) = s + Nat.max c (k - 1 - s) := by
  have hks : k = (k - 1) + 1 := (Nat.sub_add_cancel hk).symm
  generalize k - 1 = m at hks hbound
  subst hks
  have hm2 : m + 1 + 1 = m + 2 := rfl
  rw [hm2] at ⊢ hbound
  cases le_or_lt_c (s + c) m with
  | inl hle =>
    have h2 : 2 ≤ m + 2 - (s + c) := by
      have : s + c + 2 ≤ m + 2 := Nat.add_le_add_right hle 2
      exact Nat.le_sub_of_add_le' this
    have hmin : Nat.min 2 (m + 2 - (s + c)) = 2 := Nat.min_eq_left h2
    have hcle : c ≤ m - s := Nat.le_sub_of_add_le' hle
    have hmax : Nat.max c (m - s) = m - s := Nat.max_eq_right hcle
    have hsle : s ≤ m := Nat.le_trans (Nat.le_add_right s c) hle
    rw [hmin, Nat.sub_self, Nat.add_zero, hmax, Nat.add_sub_of_le hsle]
  | inr hgt =>
    have hklt : m + 2 - (s + c) < 2 := by
      have hsucc : m + 1 ≤ s + c := hgt
      have h1 : m + 2 - (s + c) ≤ 1 := by
        have hx : (m + 2 - (s + c)) + (s + c) = m + 2 := Nat.sub_add_cancel hbound
        cases le_or_lt_c (m + 2 - (s + c)) 1 with
        | inl ha => exact ha
        | inr hb =>
          have h2le : 2 + (s + c) ≤ m + 2 := by
            rw [← hx]
            exact Nat.add_le_add_right hb (s + c)
          have hm3 : m + 3 ≤ s + c + 2 := Nat.add_le_add_right hsucc 2
          have h2comm : s + c + 2 ≤ m + 2 := (Nat.add_comm 2 (s + c)) ▸ h2le
          exact absurd (Nat.le_trans hm3 h2comm) (Nat.not_le_of_gt (Nat.lt_succ_self (m + 2)))
      exact Nat.lt_succ_of_le h1
    have hmin : Nat.min 2 (m + 2 - (s + c)) = m + 2 - (s + c) := Nat.min_eq_right (Nat.le_of_lt hklt)
    have hkm1 : m - s ≤ c := by
      cases le_or_lt_c (m - s) c with
      | inl hc => exact hc
      | inr hc =>
        have h1 : c + 1 ≤ m - s := hc
        have hsle : s ≤ m := by
          cases le_or_lt_c s m with
          | inl h => exact h
          | inr h =>
            have hz : m - s = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt h)
            rw [hz] at hc
            exact absurd hc (Nat.not_lt_zero c)
        have h2 : s + c + 1 ≤ m := by
          rw [Nat.add_assoc]
          have : c + 1 + s ≤ (m - s) + s := Nat.add_le_add_right h1 s
          rw [Nat.sub_add_cancel hsle, Nat.add_comm (c + 1) s, ← Nat.add_assoc] at this
          exact this
        exact absurd (Nat.lt_trans hgt h2) (Nat.lt_irrefl _)
    have hmax : Nat.max c (m - s) = c := Nat.max_eq_left hkm1
    have hdiff : m + (2 - (m + 2 - (s + c))) = s + c := by
      have hsub1 : m + 2 - (s + c) ≤ 2 := Nat.le_of_lt hklt
      calc
        m + (2 - (m + 2 - (s + c))) = m + 2 - (m + 2 - (s + c)) := (Nat.add_sub_assoc hsub1 m).symm
        _ = s + c := Nat.sub_sub_self hbound
    rw [hmin, hmax, hdiff]

theorem t05_q0_star_contribution (D A : Nat) :
    Nat.max D (2 * A - D) = D + 2 * (A - D) := by
  change (if D ≤ 2 * A - D then 2 * A - D else D) = D + 2 * (A - D)
  cases le_or_lt_c A D with
  | inl had =>
    have h2 : 2 * A ≤ D + D := Nat.two_mul A ▸ Nat.add_le_add had had
    have hle : 2 * A - D ≤ D := Nat.sub_le_of_le_add h2
    rw [Nat.sub_eq_zero_of_le had, Nat.mul_zero, Nat.add_zero]
    split
    · rename_i hdl
      exact Nat.le_antisymm hle hdl
    · rfl
  | inr hda =>
    have hex : 2 * A - D = D + 2 * (A - D) := by
      have hsub : A = D + (A - D) := (Nat.add_sub_of_le (Nat.le_of_lt hda)).symm
      calc
        2 * A - D = 2 * (D + (A - D)) - D := by rw [← hsub]
        _ = D + D + 2 * (A - D) - D := by rw [Nat.mul_add, Nat.two_mul D]
        _ = D + (D + 2 * (A - D)) - D := by rw [Nat.add_assoc]
        _ = D + 2 * (A - D) := Nat.add_sub_cancel_left D (D + 2 * (A - D))
    rw [hex]
    split
    · rfl
    · rename_i hneg
      exact absurd (Nat.le_add_right D (2 * (A - D))) hneg

theorem t06_phi_q0_formula (n nN nSroot ess : Nat) (hn : 2 ≤ n)
    (hcount : nN + (nSroot + 1) = n - 1) :
    3 * (n - 1) + nN + 3 + nSroot + 2 * ess = 4 * n - 2 + 2 * ess := by
  have h1 : 3 * (n - 1) + nN + 3 + nSroot = 3 * (n - 1) + (nN + (nSroot + 1)) + 2 := by
    have h3 : (3 : Nat) = 1 + 2 := rfl
    rw [h3]
    ac_rfl
  have h4n : 4 * (n - 1) + 2 = 4 * n - 2 := by
    have hsplit : n = (n - 2) + 2 := (Nat.sub_add_cancel hn).symm
    generalize n - 2 = d at hsplit
    subst hsplit
    have hn1 : d + 2 - 1 = d + 1 := rfl
    rw [hn1, Nat.mul_add, Nat.mul_add]
    have ha : 4 * d + 4 * 1 + 2 = 4 * d + 6 := rfl
    have hb : 4 * d + 4 * 2 - 2 = 4 * d + 6 := rfl
    rw [ha, hb]
  rw [h1, hcount]
  have h34 : 3 * (n - 1) + (n - 1) + 2 = 4 * (n - 1) + 2 := by
    rw [← Nat.succ_mul 3 (n - 1)]
  rw [h34, h4n]

theorem t07_q2_connector_min_bound (u : Nat) : Nat.min u (2 - u) ≤ 1 := by
  cases u with
  | zero => decide
  | succ u1 =>
    cases u1 with
    | zero => decide
    | succ u2 =>
      have h0 : 2 - (u2 + 2) = 0 := Nat.sub_eq_zero_of_le (Nat.le_add_left 2 u2)
      have hmin : (u2 + 1 + 1).min 0 = 0 := Nat.min_eq_right (Nat.zero_le _)
      rw [h0, hmin]
      decide

theorem t08_q0_blossom_large_cut (cMinusF cardF sInCminusF sOutF : Nat)
    (hcut : 3 ≤ cMinusF + cardF) (hlower : cMinusF ≤ sInCminusF) (hupper : sOutF ≤ 2 * cardF) :
    3 ≤ sInCminusF + (3 * cardF - sOutF) := by
  have hterm : cardF ≤ 3 * cardF - sOutF := by
    have : cardF + sOutF ≤ 3 * cardF := by
      have h3 : cardF + 2 * cardF = 3 * cardF := by
        calc
          cardF + 2 * cardF = 1 * cardF + 2 * cardF := by rw [Nat.one_mul]
          _ = (1 + 2) * cardF := (Nat.add_mul 1 2 cardF).symm
          _ = 3 * cardF := rfl
      rw [← h3]
      exact Nat.add_le_add_left hupper cardF
    exact Nat.le_sub_of_add_le this
  exact Nat.le_trans hcut (Nat.add_le_add hlower hterm)

theorem t09_subtour_y_local_bound_pos (u a t d : Nat)
    (hd : 2 * a ≤ 64 + u + 2 * t + d) :
    5 * a - 64 - 2 * d - u ≤ 64 + u + a + 4 * t := by
  rw [Nat.sub_sub, Nat.sub_sub]
  apply Nat.sub_le_of_le_add
  have hd2 : 4 * a ≤ 128 + 2 * u + 4 * t + 2 * d := by
    calc
      4 * a = 2 * (2 * a) := by rw [← Nat.mul_assoc]
      _ ≤ 2 * (64 + u + 2 * t + d) := Nat.mul_le_mul_left 2 hd
      _ = 128 + 2 * u + 4 * t + 2 * d := by
        rw [Nat.mul_add, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc]
  have hmain : 5 * a ≤ 128 + 2 * u + 4 * t + 2 * d + a := by
    have h5 : 5 * a = 4 * a + a := by rw [Nat.succ_mul 4 a]
    rw [h5]
    exact Nat.add_le_add_right hd2 a
  have hrear : 128 + 2 * u + 4 * t + 2 * d + a = 64 + u + a + 4 * t + (64 + (2 * d + u)) := by
    rw [Nat.two_mul u]
    have h128 : (128 : Nat) = 64 + 64 := rfl
    rw [h128]
    ac_rfl
  exact Nat.le_trans hmain (Nat.le_of_eq hrear)

theorem t10_subtour_y_local_bound_zero_d (u a t : Nat) (ha : a ≤ 32) :
    5 * a - 64 - u ≤ 64 + u + a + 4 * t := by
  rw [Nat.sub_sub]
  apply Nat.sub_le_of_le_add
  have h4 : 4 * a ≤ 128 := Nat.mul_le_mul_left 4 ha
  have h5 : 5 * a ≤ 128 + a := by
    have hmul : 5 * a = 4 * a + a := Nat.succ_mul 4 a
    rw [hmul]
    exact Nat.add_le_add_right h4 a
  have hrear : 128 + a ≤ (64 + u + a + 4 * t) + (64 + u) := by
    have hbase : 128 + a = (64 + a) + 64 := by
      have h128 : (128 : Nat) = 64 + 64 := rfl
      rw [h128]
      ac_rfl
    have hgrow : (64 + a) + 64 ≤ (64 + u + a + 4 * t) + (64 + u) := by
      have hl : 64 + a ≤ 64 + u + a + 4 * t := by
        have hx : 64 + u + a + 4 * t = (64 + a) + (u + 4 * t) := by ac_rfl
        rw [hx]
        exact Nat.le_add_right _ _
      exact Nat.add_le_add hl (Nat.le_add_right 64 u)
    exact Nat.le_trans (Nat.le_of_eq hbase) hgrow
  exact Nat.le_trans h5 hrear

theorem t11_subtour_y_connector_chain_bound (z c2 u a t : Nat)
    (hz : z ≤ 2 * t) (hc2 : c2 ≤ u + a) :
    64 + 2 * z + c2 ≤ 64 + u + a + 4 * t := by
  have hz2 : 2 * z ≤ 4 * t := by
    calc 2 * z ≤ 2 * (2 * t) := Nat.mul_le_mul_left 2 hz
    _ = 4 * t := by rw [← Nat.mul_assoc]
  have hsum : 64 + 2 * z + c2 ≤ 64 + 4 * t + (u + a) :=
    Nat.add_le_add (Nat.add_le_add_left hz2 64) hc2
  have hr : 64 + 4 * t + (u + a) = 64 + u + a + 4 * t := by ac_rfl
  exact hr ▸ hsum

theorem t12_subtour_global_89_64_bound (n : Nat) (hn : 4 ≤ n) :
    64 * n + 24 * (n - 2) + (n - 4) = 89 * n - 52 := by
  have hsplit : n = (n - 4) + 4 := (Nat.sub_add_cancel hn).symm
  generalize n - 4 = d at hsplit
  subst hsplit
  have h2 : d + 4 - 2 = d + 2 := rfl
  rw [h2, Nat.mul_add, Nat.mul_add, Nat.mul_add]
  have hx : 64 * d + 64 * 4 + (24 * d + 24 * 2) + d = 89 * d + 304 := by
    have ha : 64 * d + 24 * d + d = 89 * d := by
      have : 89 * d = (64 + 24 + 1) * d := rfl
      rw [this, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    calc
      64 * d + 64 * 4 + (24 * d + 24 * 2) + d
          = (64 * d + 24 * d + d) + (64 * 4 + 24 * 2) := by ac_rfl
      _ = 89 * d + 304 := by rw [ha]
  have hy : 89 * d + 89 * 4 - 52 = 89 * d + 304 := rfl
  rw [hx, hy]

theorem t13_general_L_stronger_identity (n L : Nat) (hn : 1 ≤ n) (hnl : n ≤ L) :
    89 * n + 72 * (L - n) - 52 + 17 * (L - n) = 89 * L - 52 := by
  have h1 : L = n + (L - n) := (Nat.add_sub_of_le hnl).symm
  have h2 : n = (n - 1) + 1 := (Nat.sub_add_cancel hn).symm
  generalize n - 1 = k at h2
  generalize L - n = d at h1
  subst h2
  rw [h1, Nat.mul_add, Nat.mul_add]
  have h89 : 89 * (k + 1) = 89 * k + 89 := by rw [Nat.mul_add, Nat.mul_one]
  rw [h89]
  have hsub : 89 * k + 89 + 72 * d - 52 = 89 * k + 72 * d + 37 := by
    have h89s : (89 : Nat) = 37 + 52 := rfl
    have : 89 * k + 89 + 72 * d = (89 * k + 72 * d + 37) + 52 := by
      rw [h89s]
      ac_rfl
    rw [this, Nat.add_sub_cancel]
  have hsub2 : 89 * k + 89 + 89 * d - 52 = 89 * k + 89 * d + 37 := by
    have h89s : (89 : Nat) = 37 + 52 := rfl
    have : 89 * k + 89 + 89 * d = (89 * k + 89 * d + 37) + 52 := by
      rw [h89s]
      ac_rfl
    rw [this, Nat.add_sub_cancel]
  rw [hsub, hsub2]
  have hcomb : 72 * d + 17 * d = 89 * d := by
    have : 89 * d = (72 + 17) * d := rfl
    rw [this, Nat.add_mul]
  calc
    89 * k + 72 * d + 37 + 17 * d = 89 * k + (72 * d + 17 * d) + 37 := by ac_rfl
    _ = 89 * k + 89 * d + 37 := by rw [hcomb]

theorem t14_general_L_beats_89_64_strict (n L : Nat) (hn : 1 ≤ n) (hnl : n ≤ L) :
    89 * n + 72 * (L - n) - 52 < 89 * L := by
  have hid := t13_general_L_stronger_identity n L hn hnl
  have hle : 89 * n + 72 * (L - n) - 52 ≤ 89 * L - 52 := by
    rw [← hid]
    exact Nat.le_add_right _ _
  have hLpos : 52 ≤ 89 * L := by
    have : 1 ≤ L := Nat.le_trans hn hnl
    calc 52 ≤ 89 * 1 := by decide
    _ ≤ 89 * L := Nat.mul_le_mul_left 89 this
  have hlt : 89 * L - 52 < 89 * L := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 52) hLpos) (by decide)
  exact Nat.lt_of_le_of_lt hle hlt

theorem t15_quartic_xinit_value (n nN nSroot : Nat) (hn : 2 ≤ n)
    (hcount : nN + (nSroot + 1) = n - 1) :
    4 * (n - 1) + nN + 4 + nSroot = 5 * n - 2 := by
  have hs : n = (n - 2) + 2 := (Nat.sub_add_cancel hn).symm
  generalize n - 2 = d at hs
  subst hs
  have hn1 : d + 2 - 1 = d + 1 := rfl
  rw [hn1] at hcount ⊢
  have ha : 4 * (d + 1) + nN + 4 + nSroot = 4 * (d + 1) + (nN + (nSroot + 1)) + 3 := by
    have h4 : (4 : Nat) = 1 + 3 := rfl
    rw [h4]
    ac_rfl
  rw [ha, hcount, Nat.mul_add, Nat.mul_one]
  have hl : 4 * d + 4 + (d + 1) + 3 = 5 * d + 8 := by
    calc
      4 * d + 4 + (d + 1) + 3 = (4 * d + d) + (4 + 1 + 3) := by ac_rfl
      _ = 5 * d + 8 := by rw [← Nat.succ_mul 4 d]
  have hr : 5 * (d + 2) - 2 = 5 * d + 8 := by
    rw [Nat.mul_add]
    rfl
  rw [hl, hr]

theorem t16_quartic_violation_three_quarter :
    1 + 1 + 1 < 4 ∧ 2 + 1 + 1 = 4 ∧ 2 + 1 + 1 ≥ 4 := by
  decide

theorem t17_quartic_paid_increases_bound (n p : Nat) (hn : 2 ≤ n) (hp : 5 * p ≤ n - 2) :
    5 * (5 * n - 2) + 5 * p ≤ 26 * n - 12 := by
  have hs : n = (n - 2) + 2 := (Nat.sub_add_cancel hn).symm
  generalize n - 2 = d at hs hp
  subst hs
  have h5n : 5 * (d + 2) - 2 = 5 * d + 8 := by
    rw [Nat.mul_add]
    rfl
  have h26 : 26 * (d + 2) - 12 = 26 * d + 40 := by
    rw [Nat.mul_add]
    rfl
  rw [h5n, h26, Nat.mul_add, ← Nat.mul_assoc]
  have h25 : 5 * 5 = 25 := rfl
  have h40 : 5 * 8 = 40 := rfl
  rw [h25, h40]
  have hbound : 25 * d + 40 + 5 * p ≤ 25 * d + 40 + d :=
    Nat.add_le_add_left hp (25 * d + 40)
  have h26d : 25 * d + 40 + d = 26 * d + 40 := by
    have : 26 * d = 25 * d + d := by rw [Nat.succ_mul 25 d]
    rw [this]
    ac_rfl
  exact h26d ▸ hbound

theorem t18_quartic_beats_four_thirds (n : Nat) (hn : 3 ≤ n) :
    3 * (13 * n - 6) < 10 * (4 * n - 2) := by
  have hs : n = (n - 3) + 3 := (Nat.sub_add_cancel hn).symm
  generalize n - 3 = d at hs
  subst hs
  have hl : 3 * (13 * (d + 3) - 6) = 39 * d + 99 := by
    have ha : 13 * (d + 3) - 6 = 13 * d + 33 := by
      rw [Nat.mul_add]
      rfl
    rw [ha, Nat.mul_add, ← Nat.mul_assoc]
  have hr : 10 * (4 * (d + 3) - 2) = 40 * d + 100 := by
    have hb : 4 * (d + 3) - 2 = 4 * d + 10 := by
      rw [Nat.mul_add]
      rfl
    rw [hb, Nat.mul_add, ← Nat.mul_assoc]
  rw [hl, hr]
  have h40 : 40 * d = 39 * d + d := Nat.succ_mul 39 d
  rw [h40]
  have hlt : 39 * d + 99 < 39 * d + 100 := Nat.add_lt_add_left (by decide) (39 * d)
  exact Nat.lt_of_lt_of_le hlt (by
    have hre : 39 * d + d + 100 = (39 * d + 100) + d := by ac_rfl
    rw [hre]
    exact Nat.le_add_right _ _)

theorem t19_circulation_ms_dominance (n c : Nat) (hn : 1 ≤ n) (hc : c + 2 < n) :
    4 * n + 2 * c - 2 < 6 * (n - 1) := by
  have h3le : 3 ≤ n := Nat.le_trans (Nat.le_add_left 3 c) hc
  have hsplit : n = (n - 3) + 3 := (Nat.sub_add_cancel h3le).symm
  generalize n - 3 = d at hsplit hc
  subst hsplit
  have hcd : c < d + 1 := by
    have : c + 2 < (d + 1) + 2 := by
      have hre : (d + 1) + 2 = d + 3 := by ac_rfl
      exact hre ▸ hc
    exact Nat.lt_of_add_lt_add_right this
  have hl : 4 * (d + 3) + 2 * c - 2 = 4 * d + 2 * c + 10 := by
    rw [Nat.mul_add]
    have h12 : 4 * 3 = 12 := rfl
    rw [h12]
    have hx : 4 * d + 12 + 2 * c - 2 = 4 * d + 2 * c + 12 - 2 := by
      have : 4 * d + 12 + 2 * c = 4 * d + 2 * c + 12 := by ac_rfl
      rw [this]
    rw [hx]
    rfl
  have hr : 6 * (d + 3 - 1) = 6 * d + 12 := by
    have : d + 3 - 1 = d + 2 := rfl
    rw [this, Nat.mul_add]
  rw [hl, hr]
  have h2c : 2 * c ≤ 2 * d := by
    have : c ≤ d := Nat.le_of_lt_succ hcd
    exact Nat.mul_le_mul_left 2 this
  have hle : 4 * d + 2 * c + 10 ≤ 4 * d + 2 * d + 10 :=
    Nat.add_le_add_right (Nat.add_le_add_left h2c (4 * d)) 10
  have h6 : 4 * d + 2 * d + 10 = 6 * d + 10 := by
    have : 6 * d = (4 + 2) * d := rfl
    rw [this, Nat.add_mul]
  rw [h6] at hle
  exact Nat.lt_of_le_of_lt hle (Nat.add_lt_add_left (by decide) (6 * d))

theorem t20_subcubic_zero_excess_bound (t a : Nat) (ht : t ≤ 1) (ha : a ≤ 3 * t) :
    a ≤ 3 :=
  Nat.le_trans ha (Nat.mul_le_mul_left 3 ht)

end GraphicTspBmatchings
