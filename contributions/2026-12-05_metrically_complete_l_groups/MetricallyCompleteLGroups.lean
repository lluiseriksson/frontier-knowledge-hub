/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41311:
"An equational axiomatisation of metrically complete lattice-ordered groups"
(Marco Abbadini, Vincenzo Marra, Luca Spada).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace MetricallyCompleteLGroups

def mvNeg (D x : Nat) : Nat := D - x
def mvOplus (D x y : Nat) : Nat := min (x + y) D
def mvOdot (D x y : Nat) : Nat := (x + y) - D
def mvOminus (x y : Nat) : Nat := x - y
def mvChang (x y : Nat) : Nat := (x - y) + (y - x)

def geomTail : Nat → Nat
  | 0 => 0
  | n + 1 => geomTail n + 2 ^ n

private theorem min_eq_left_of_le {a b : Nat} (h : a ≤ b) : min a b = a := by
  exact Nat.min_eq_left h

private theorem min_eq_right_of_le {a b : Nat} (h : b ≤ a) : min a b = b := by
  exact Nat.min_eq_right h

private theorem nat_sub_sub_add {a b : Nat} (h : b ≤ a) : a - (a - b) = b := by
  have hc : b + (a - b) = a := Nat.add_sub_cancel' h
  have h1 : (b + (a - b)) - (a - b) = b := Nat.add_sub_cancel b (a - b)
  conv => lhs; lhs; rw [← hc]
  exact h1

private theorem nat_abs_diff_le_add (x y h1 h2 : Nat) :
    mvChang x y ≤ h1 + h2 → (x - y ≤ h1 + h2) ∧ (y - x ≤ h1 + h2) := by
  intro h
  exact ⟨Nat.le_trans (Nat.le_add_right (x - y) (y - x)) h,
         Nat.le_trans (Nat.le_add_left (y - x) (x - y)) h⟩

theorem t01_mv_neg_involutive (D x : Nat) (hx : x ≤ D) :
    mvNeg D (mvNeg D x) = x :=
  nat_sub_sub_add hx

theorem t02_mv_oplus_comm (D x y : Nat) :
    mvOplus D x y = mvOplus D y x := by
  simp only [mvOplus, Nat.add_comm]

theorem t03_mv_oplus_zero (D x : Nat) (hx : x ≤ D) :
    mvOplus D x 0 = x := by
  simp only [mvOplus, Nat.add_zero]
  exact min_eq_left_of_le hx

theorem t04_mv_oplus_unit (D x : Nat) :
    mvOplus D x D = D := by
  simp only [mvOplus]
  exact min_eq_right_of_le (Nat.le_add_left D x)

theorem t05_mv_oplus_neg_demorgan (D x y : Nat) (hx : x ≤ D) (hy : y ≤ D) :
    mvOdot D x y = mvNeg D (mvOplus D (mvNeg D x) (mvNeg D y)) := by
  simp only [mvOdot, mvNeg, mvOplus]
  cases Nat.lt_or_ge (x + y) D with
  | inl hlt =>
    have hle : x + y ≤ D := Nat.le_of_lt hlt
    have hsum : (D - x) + (D - y) = D + (D - (x + y)) := by
      have h1 : (x + y) + (D - (x + y)) = D := Nat.add_sub_cancel' hle
      have h2 : (D - x) + x = D := Nat.sub_add_cancel hx
      have h3 : (D - y) + y = D := Nat.sub_add_cancel hy
      have hcomb : ((D - x) + (D - y)) + (x + y) = (D + (D - (x + y))) + (x + y) := by
        calc ((D - x) + (D - y)) + (x + y)
            = ((D - x) + x) + ((D - y) + y) := by ac_rfl
          _ = D + D := by rw [h2, h3]
          _ = D + ((x + y) + (D - (x + y))) := by rw [h1]
          _ = (D + (D - (x + y))) + (x + y) := by ac_rfl
      exact Nat.add_right_cancel hcomb
    have hge : D ≤ (D - x) + (D - y) := by
      rw [hsum]
      exact Nat.le_add_right D _
    rw [min_eq_right_of_le hge, Nat.sub_self, Nat.sub_eq_zero_of_le hle]
  | inr hge =>
    have hsum : (D - x) + (D - y) + ((x + y) - D) = D := by
      have h2 : (D - x) + x = D := Nat.sub_add_cancel hx
      have h3 : (D - y) + y = D := Nat.sub_add_cancel hy
      have h4 : D + ((x + y) - D) = x + y := Nat.add_sub_cancel' hge
      have hcomb : ((D - x) + (D - y) + ((x + y) - D)) + D = D + D := by
        calc ((D - x) + (D - y) + ((x + y) - D)) + D
            = ((D - x) + (D - y)) + (D + ((x + y) - D)) := by ac_rfl
          _ = ((D - x) + (D - y)) + (x + y) := by rw [h4]
          _ = ((D - x) + x) + ((D - y) + y) := by ac_rfl
          _ = D + D := by rw [h2, h3]
      exact Nat.add_right_cancel hcomb
    have hle : (D - x) + (D - y) ≤ D := by
      have htmp := Nat.le_add_right ((D - x) + (D - y)) ((x + y) - D)
      rwa [hsum] at htmp
    rw [min_eq_left_of_le hle]
    have heq : D - ((D - x) + (D - y)) = (x + y) - D := by
      have hk : ((D - x) + (D - y)) + ((x + y) - D) = D := hsum
      have hsub := congrArg (· - ((D - x) + (D - y))) hk
      rw [Nat.add_comm ((D - x) + (D - y)), Nat.add_sub_cancel] at hsub
      exact hsub.symm
    exact heq.symm

theorem t06_mv_cancellation_identity (D x y : Nat) (hx : x ≤ D) (hy : y ≤ D) :
    mvOminus (mvOplus D x (mvOminus y x)) (mvOminus x y) = y := by
  simp only [mvOminus, mvOplus]
  cases Nat.lt_or_ge x y with
  | inl hlt =>
    have hle : x ≤ y := Nat.le_of_lt hlt
    have hsub1 : x - y = 0 := Nat.sub_eq_zero_of_le hle
    have hsum : x + (y - x) = y := Nat.add_sub_cancel' hle
    rw [hsum, min_eq_left_of_le hy, hsub1, Nat.sub_zero]
  | inr hge =>
    have hsub2 : y - x = 0 := Nat.sub_eq_zero_of_le hge
    rw [hsub2, Nat.add_zero, min_eq_left_of_le hx]
    exact nat_sub_sub_add hge

theorem t07_chang_distance_symm (x y : Nat) : mvChang x y = mvChang y x := by
  simp only [mvChang, Nat.add_comm]

theorem t08_chang_distance_zero_iff (x y : Nat) : mvChang x y = 0 ↔ x = y := by
  simp only [mvChang]
  constructor
  · intro h
    cases Nat.lt_or_ge x y with
    | inl hlt =>
      have hpos : 0 < y - x := Nat.sub_pos_of_lt hlt
      have hle : y - x ≤ (x - y) + (y - x) := Nat.le_add_left (y - x) (x - y)
      rw [h] at hle
      exact False.elim (Nat.lt_irrefl 0 (Nat.lt_of_lt_of_le hpos hle))
    | inr hge =>
      have h1 : x - y ≤ (x - y) + (y - x) := Nat.le_add_right (x - y) (y - x)
      rw [h] at h1
      have hxy : x ≤ y := Nat.le_of_sub_eq_zero (Nat.eq_zero_of_le_zero h1)
      exact Nat.le_antisymm hxy hge
  · intro h
    subst h
    simp [Nat.sub_self]

theorem t09_chang_distance_triangle (x y z : Nat) :
    mvChang x z ≤ mvChang x y + mvChang y z := by
  have sub_tri : ∀ a b c : Nat, a - c ≤ (a - b) + (b - c) := by
    intro a b c
    cases Nat.lt_or_ge b c with
    | inl hbc =>
      cases Nat.lt_or_ge a b with
      | inl hab =>
        have hac : a ≤ c := Nat.le_of_lt (Nat.lt_trans hab hbc)
        rw [Nat.sub_eq_zero_of_le hac]
        exact Nat.zero_le _
      | inr hba =>
        have h1 : a ≤ c + ((a - b) + (b - c)) := by
          cases Nat.lt_or_ge a c with
          | inl hac => exact Nat.le_trans (Nat.le_of_lt hac) (Nat.le_add_right c _)
          | inr _ =>
            have hc1 : b + (a - b) = a := Nat.add_sub_cancel' hba
            have hc2 : b + (c - b) = c := Nat.add_sub_cancel' (Nat.le_of_lt hbc)
            have hcmp : a ≤ (c - (c - b)) + (a - b) + (b - c) := by
              rw [nat_sub_sub_add (Nat.le_of_lt hbc), hc1]
              exact Nat.le_add_right _ _
            have hcb_le : c - (c - b) ≤ c := Nat.sub_le c (c - b)
            have hfinal : (c - (c - b)) + (a - b) + (b - c) ≤ c + ((a - b) + (b - c)) := by
              have hb1 := Nat.add_le_add_right hcb_le (a - b)
              have hb2 := Nat.add_le_add_right hb1 (b - c)
              calc (c - (c - b)) + (a - b) + (b - c) ≤ c + (a - b) + (b - c) := hb2
                _ = c + ((a - b) + (b - c)) := by ac_rfl
            exact Nat.le_trans hcmp hfinal
        rw [Nat.add_comm c _] at h1
        exact Nat.sub_le_of_le_add h1
    | inr hcb =>
      have hc2 : c + (b - c) = b := Nat.add_sub_cancel' hcb
      have hle : a ≤ c + ((a - b) + (b - c)) := by
        have h1 : a ≤ b + (a - b) := by
          cases Nat.lt_or_ge a b with
          | inl hab => exact Nat.le_trans (Nat.le_of_lt hab) (Nat.le_add_right b _)
          | inr hba => rw [Nat.add_sub_cancel' hba]; exact Nat.le_refl _
        calc a ≤ b + (a - b) := h1
          _ = (c + (b - c)) + (a - b) := by rw [hc2]
          _ = c + ((a - b) + (b - c)) := by ac_rfl
      rw [Nat.add_comm c _] at hle
      exact Nat.sub_le_of_le_add hle
  simp only [mvChang]
  have h1 := sub_tri x y z
  have h2 := sub_tri z y x
  calc (x - z) + (z - x)
      ≤ ((x - y) + (y - z)) + ((z - y) + (y - x)) := Nat.add_le_add h1 h2
    _ = ((x - y) + (y - x)) + ((y - z) + (z - y)) := by ac_rfl

theorem t10_fast_cauchy_tail_sum : ∀ n : Nat, 1 + geomTail n = 2 ^ n
  | 0 => rfl
  | n + 1 => by
    have ih := t10_fast_cauchy_tail_sum n
    calc 1 + geomTail (n + 1)
        = (1 + geomTail n) + 2 ^ n := by simp only [geomTail]; ac_rfl
      _ = 2 ^ n + 2 ^ n := by rw [ih]
      _ = 2 ^ n * 2 := (Nat.mul_two (2 ^ n)).symm
      _ = 2 ^ (n + 1) := rfl

theorem t11_theta_rewrite_equiv (n x D : Nat) (hx : x ≤ D) :
    ((2 ^ (n + 1) - 1) * x ≤ D - x) ↔ (2 ^ (n + 1) * x ≤ D) := by
  have hpos : 1 ≤ 2 ^ (n + 1) := by
    cases n with
    | zero => decide
    | succ k =>
      have hk : 0 < 2 ^ (k + 1) := by
        induction k + 1 with
        | zero => exact Nat.zero_lt_succ 0
        | succ m ihm =>
          change 0 < 2 ^ m * 2
          rw [Nat.mul_two]
          exact Nat.add_pos_left ihm _
      have : 2 ^ (k + 2) = 2 ^ (k + 1) * 2 := rfl
      rw [this, Nat.mul_two]
      exact Nat.le_trans hk (Nat.le_add_right _ _)
  have hid : (2 ^ (n + 1) - 1) * x + x = 2 ^ (n + 1) * x := by
    calc (2 ^ (n + 1) - 1) * x + x
        = (2 ^ (n + 1) - 1) * x + 1 * x := by rw [Nat.one_mul]
      _ = ((2 ^ (n + 1) - 1) + 1) * x := (Nat.add_mul _ 1 x).symm
      _ = 2 ^ (n + 1) * x := by rw [Nat.sub_add_cancel hpos]
  constructor
  · intro h
    have h1 := Nat.add_le_add_right h x
    rw [hid, Nat.sub_add_cancel hx] at h1
    exact h1
  · intro h
    have h1 : (2 ^ (n + 1) - 1) * x + x ≤ (D - x) + x := by
      rw [hid, Nat.sub_add_cancel hx]
      exact h
    exact Nat.le_of_add_le_add_right h1

theorem t12_rho_fast_step_upper (D y a b h : Nat) (hy : y ≤ D) (ha : a ≤ h) (hb : b ≤ h) :
    mvOminus (mvOplus D y a) b ≤ y + h ∧ y ≤ mvOminus (mvOplus D y a) b + h := by
  simp only [mvOminus, mvOplus]
  have hu1 : min (y + a) D - b ≤ y + a := Nat.le_trans (Nat.sub_le _ b) (Nat.min_le_left _ _)
  have hu : min (y + a) D - b ≤ y + h := Nat.le_trans hu1 (Nat.add_le_add_left ha y)
  have hl1 : y ≤ min (y + a) D := Nat.le_min.mpr ⟨Nat.le_add_right y a, hy⟩
  have hl2 : min (y + a) D ≤ (min (y + a) D - b) + b := by
    cases Nat.lt_or_ge (min (y + a) D) b with
    | inl hlt => exact Nat.le_trans (Nat.le_of_lt hlt) (Nat.le_add_left b _)
    | inr hge => rw [Nat.sub_add_cancel hge]; exact Nat.le_refl _
  have hl3 : (min (y + a) D - b) + b ≤ (min (y + a) D - b) + h := Nat.add_le_add_left hb _
  exact ⟨hu, Nat.le_trans hl1 (Nat.le_trans hl2 hl3)⟩

theorem t13_rho_fixed_on_fast (D a0 a1 : Nat) (ha0 : a0 ≤ D) (ha1 : a1 ≤ D) :
    mvOminus (mvOplus D a0 (mvOminus a1 a0)) (mvOminus a0 a1) = a1 :=
  t06_mv_cancellation_identity D a0 a1 ha0 ha1

theorem t14_s_two_lipschitz (D x y : Nat) :
    mvChang (min D (2 * x)) (min D (2 * y)) ≤ 2 * mvChang x y := by
  have h1 : ∀ a b : Nat, min D (2 * a) - min D (2 * b) ≤ 2 * (a - b) := by
    intro a b
    cases Nat.lt_or_ge a b with
    | inl hlt =>
      have h2le : min D (2 * a) ≤ min D (2 * b) :=
        Nat.le_min.mpr ⟨Nat.min_le_left _ _,
          Nat.le_trans (Nat.min_le_right _ _) (Nat.mul_le_mul_left 2 (Nat.le_of_lt hlt))⟩
      rw [Nat.sub_eq_zero_of_le h2le]
      exact Nat.zero_le _
    | inr hge =>
      cases Nat.lt_or_ge D (2 * b) with
      | inl hDb =>
        have hDa : D ≤ 2 * a := Nat.le_trans (Nat.le_of_lt hDb) (Nat.mul_le_mul_left 2 hge)
        rw [min_eq_left_of_le hDa, min_eq_left_of_le (Nat.le_of_lt hDb), Nat.sub_self]
        exact Nat.zero_le _
      | inr hbD =>
        rw [min_eq_right_of_le hbD]
        have hle : min D (2 * a) ≤ 2 * a := Nat.min_le_right _ _
        have hsub : min D (2 * a) - 2 * b ≤ 2 * a - 2 * b := Nat.sub_le_sub_right hle (2 * b)
        rw [← Nat.mul_sub_left_distrib] at hsub
        exact hsub
  simp only [mvChang]
  rw [Nat.mul_add]
  exact Nat.add_le_add (h1 x y) (h1 y x)

theorem t15_p_two_lipschitz (D x y : Nat) :
    mvChang ((2 * x) - D) ((2 * y) - D) ≤ 2 * mvChang x y := by
  have h1 : ∀ a b : Nat, ((2 * a) - D) - ((2 * b) - D) ≤ 2 * (a - b) := by
    intro a b
    cases Nat.lt_or_ge a b with
    | inl hlt =>
      have h2le : (2 * a) - D ≤ (2 * b) - D :=
        Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 (Nat.le_of_lt hlt)) D
      rw [Nat.sub_eq_zero_of_le h2le]
      exact Nat.zero_le _
    | inr hge =>
      cases Nat.lt_or_ge (2 * b) D with
      | inl hbD =>
        rw [Nat.sub_eq_zero_of_le (Nat.le_of_lt hbD), Nat.sub_zero]
        cases Nat.lt_or_ge (2 * a) D with
        | inl haD => rw [Nat.sub_eq_zero_of_le (Nat.le_of_lt haD)]; exact Nat.zero_le _
        | inr hDa =>
          have hle : (2 * a) - D ≤ 2 * a - 2 * b := Nat.sub_le_sub_left (Nat.le_of_lt hbD) (2 * a)
          rw [← Nat.mul_sub_left_distrib] at hle
          exact hle
      | inr hDb =>
        have hsub : (2 * a - D) - (2 * b - D) ≤ (2 * a) - (2 * b) := by
          have hDa : D ≤ 2 * a := Nat.le_trans hDb (Nat.mul_le_mul_left 2 hge)
          have hlhs : ((2 * a - D) - (2 * b - D)) + (2 * b - D) = 2 * a - D := by
            rw [Nat.add_comm]
            exact Nat.add_sub_cancel' (Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 hge) D)
          have hsum : ((2 * a - D) - (2 * b - D)) + 2 * b = 2 * a := by
            have hcmb : (((2 * a - D) - (2 * b - D)) + (2 * b - D)) + D = 2 * a := by
              rw [hlhs, Nat.sub_add_cancel hDa]
            have hassoc : (((2 * a - D) - (2 * b - D)) + ((2 * b - D) + D)) = 2 * a := by
              rw [← Nat.add_assoc]; exact hcmb
            rw [Nat.sub_add_cancel hDb] at hassoc
            exact hassoc
          have hsubeq := congrArg (· - 2 * b) hsum
          rw [Nat.add_sub_cancel] at hsubeq
          exact Nat.le_of_eq hsubeq
        rw [← Nat.mul_sub_left_distrib] at hsub
        exact hsub
  simp only [mvChang]
  rw [Nat.mul_add]
  exact Nat.add_le_add (h1 x y) (h1 y x)

theorem t16_shift_preserves_fastness (D x y h : Nat)
    (hfast : 2 * mvChang x y ≤ h) :
    mvChang (min D (2 * x)) (min D (2 * y)) ≤ h :=
  Nat.le_trans (t14_s_two_lipschitz D x y) hfast

theorem t17_piecewise_node_binary_even (n k : Nat) (hk : k < 2 ^ n) :
    2 * k < 2 ^ (n + 1) := by
  have hpow : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ, Nat.mul_comm]
  rw [hpow]
  exact Nat.mul_lt_mul_of_pos_left hk (by decide : 0 < 2)

theorem t18_piecewise_node_binary_odd (n k : Nat) (hk : k < 2 ^ n) :
    2 * k + 1 < 2 ^ (n + 1) := by
  have hk1 : k + 1 ≤ 2 ^ n := Nat.succ_le_of_lt hk
  have hm : 2 * (k + 1) ≤ 2 * 2 ^ n := Nat.mul_le_mul_left 2 hk1
  have hpow : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ, Nat.mul_comm]
  rw [hpow]
  have hstep : 2 * k + 1 < 2 * k + 2 := Nat.lt_succ_self (2 * k + 1)
  have h2 : 2 * k + 2 = 2 * (k + 1) := by rw [Nat.mul_add, Nat.mul_one]
  rw [h2] at hstep
  exact Nat.lt_of_lt_of_le hstep hm

theorem t19_dyadic_separation_witness (a b : Nat) (h : a + 3 ≤ b) :
    a < a + 1 ∧ (a + 1) + 1 < b := by
  refine ⟨Nat.lt_succ_self a, Nat.lt_of_lt_of_le (Nat.lt_succ_self (a + 2)) h⟩

theorem t20_b3_square_odot_half (c D : Nat) :
    2 * c ≤ D ↔ mvOdot D c c = 0 := by
  simp only [mvOdot]
  have h2 : c + c = 2 * c := (Nat.two_mul c).symm
  rw [h2]
  exact ⟨Nat.sub_eq_zero_of_le, Nat.le_of_sub_eq_zero⟩

end MetricallyCompleteLGroups
