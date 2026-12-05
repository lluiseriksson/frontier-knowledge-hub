/- Cycle #488: arXiv:2611.39319 (Benjamin Przybocki)
   The logic of floor division
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace FloorDivisionLogic

theorem t01_euclid_div_unique (x d q : Nat) (hd : 1 ≤ d)
    (hlo : d * q ≤ x) (hhi : x < d * (q + 1)) :
    x / d = q := by
  have hdpos : 0 < d := Nat.lt_of_lt_of_le (by decide : 0 < 1) hd
  have hdiv : x = d * (x / d) + x % d := (Nat.div_add_mod x d).symm
  have hmod : x % d < d := Nat.mod_lt x hdpos
  have hxlo : d * (x / d) ≤ x := by
    conv => rhs; rw [hdiv]
    exact Nat.le_add_right _ _
  have hxhi : x < d * (x / d + 1) := by
    calc
      x = d * (x / d) + x % d := hdiv
      _ < d * (x / d) + d := Nat.add_lt_add_left hmod _
      _ = d * (x / d + 1) := (Nat.mul_succ d (x / d)).symm
  cases Nat.lt_or_ge (x / d) q with
  | inl hlt =>
    have hsucc : x / d + 1 ≤ q := hlt
    have hmid : d * (x / d + 1) ≤ d * q := Nat.mul_le_mul_left d hsucc
    have hbad : x < x := Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le hxhi hmid) hlo
    exact absurd hbad (Nat.lt_irrefl x)
  | inr hge =>
    cases Nat.eq_or_lt_of_le hge with
    | inl heq => exact heq.symm
    | inr hgt =>
      have hsucc : q + 1 ≤ x / d := hgt
      have hmid : d * (q + 1) ≤ d * (x / d) := Nat.mul_le_mul_left d hsucc
      have hbad : x < x := Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le hhi hmid) hxlo
      exact absurd hbad (Nat.lt_irrefl x)

theorem t02_axiom_a1_small (n d : Nat) (hlt : n < d) : n / d = 0 := by
  have hd : 1 ≤ d := Nat.lt_of_le_of_lt (Nat.zero_le n) hlt
  apply t01_euclid_div_unique n d 0 hd (Nat.zero_le n)
  rwa [Nat.zero_add, Nat.mul_one]

theorem t03_axiom_a2_shift (x y d : Nat) (hd : 1 ≤ d) :
    (x + d * y) / d = x / d + y := by
  have hdpos : 0 < d := Nat.lt_of_lt_of_le (by decide : 0 < 1) hd
  have hdiv : x = d * (x / d) + x % d := (Nat.div_add_mod x d).symm
  have hmod : x % d < d := Nat.mod_lt x hdpos
  apply t01_euclid_div_unique (x + d * y) d (x / d + y) hd
  · calc
      d * (x / d + y) = d * (x / d) + d * y := Nat.mul_add d (x / d) y
      _ ≤ (d * (x / d) + x % d) + d * y := Nat.add_le_add_right (Nat.le_add_right _ _) _
      _ = x + d * y := by rw [← hdiv]
  · calc
      x + d * y = (d * (x / d) + x % d) + d * y := by
        conv => lhs; lhs; rw [hdiv]
      _ = (d * (x / d) + d * y) + x % d := by ac_rfl
      _ < (d * (x / d) + d * y) + d := Nat.add_lt_add_left hmod _
      _ = d * (x / d + y + 1) := by
        rw [Nat.mul_succ d (x / d + y), Nat.mul_add d (x / d) y]

theorem t04_axiom_a4_compose (x d1 d2 : Nat) (hd1 : 1 ≤ d1) (hd2 : 1 ≤ d2) :
    (x / d1) / d2 = x / (d1 * d2) := by
  have hd1p : 0 < d1 := Nat.lt_of_lt_of_le (by decide : 0 < 1) hd1
  have hd2p : 0 < d2 := Nat.lt_of_lt_of_le (by decide : 0 < 1) hd2
  have h12 : 1 ≤ d1 * d2 := Nat.mul_pos hd1p hd2p
  have hx1 : x = d1 * (x / d1) + x % d1 := (Nat.div_add_mod x d1).symm
  have hx2 : x / d1 = d2 * ((x / d1) / d2) + (x / d1) % d2 := (Nat.div_add_mod (x / d1) d2).symm
  have hm1 : x % d1 < d1 := Nat.mod_lt x hd1p
  have hm2 : (x / d1) % d2 < d2 := Nat.mod_lt (x / d1) hd2p
  symm
  apply t01_euclid_div_unique x (d1 * d2) ((x / d1) / d2) h12
  · have hq : d2 * ((x / d1) / d2) ≤ x / d1 := by
      conv => rhs; rw [hx2]
      exact Nat.le_add_right _ _
    have hxlo : d1 * (x / d1) ≤ x := by
      conv => rhs; rw [hx1]
      exact Nat.le_add_right _ _
    calc
      (d1 * d2) * ((x / d1) / d2) = d1 * (d2 * ((x / d1) / d2)) := Nat.mul_assoc d1 d2 _
      _ ≤ d1 * (x / d1) := Nat.mul_le_mul_left d1 hq
      _ ≤ x := hxlo
  · have hsucc : x / d1 + 1 ≤ d2 * ((x / d1) / d2 + 1) := by
      calc
        x / d1 + 1 = (d2 * ((x / d1) / d2) + (x / d1) % d2) + 1 := by
          conv => lhs; lhs; rw [hx2]
        _ = d2 * ((x / d1) / d2) + ((x / d1) % d2 + 1) := Nat.add_assoc _ _ 1
        _ ≤ d2 * ((x / d1) / d2) + d2 := Nat.add_le_add_left hm2 _
        _ = d2 * ((x / d1) / d2 + 1) := (Nat.mul_succ d2 _).symm
    calc
      x = d1 * (x / d1) + x % d1 := hx1
      _ < d1 * (x / d1) + d1 := Nat.add_lt_add_left hm1 _
      _ = d1 * (x / d1 + 1) := (Nat.mul_succ d1 (x / d1)).symm
      _ ≤ d1 * (d2 * ((x / d1) / d2 + 1)) := Nat.mul_le_mul_left d1 hsucc
      _ = (d1 * d2) * ((x / d1) / d2 + 1) := (Nat.mul_assoc d1 d2 _).symm

theorem t05_prop_divide_factor (x y d1 d2 : Nat) (hd1 : 1 ≤ d1) (hd2 : 1 ≤ d2) :
    (d1 * x + y) / (d1 * d2) = (x + y / d1) / d2 := by
  rw [← t04_axiom_a4_compose (d1 * x + y) d1 d2 hd1 hd2]
  have ha : (d1 * x + y) / d1 = y / d1 + x := by
    rw [Nat.add_comm (d1 * x) y]
    exact t03_axiom_a2_shift y x d1 hd1
  rw [ha, Nat.add_comm (y / d1) x]

theorem t06_hermite_a3_d2 (x : Nat) : x / 2 + (x + 1) / 2 = x := by
  have hdiv : x = 2 * (x / 2) + x % 2 := (Nat.div_add_mod x 2).symm
  have hm : x % 2 < 2 := Nat.mod_lt x (by decide)
  generalize hx : x / 2 = q
  rw [hx] at hdiv
  revert hm hdiv
  match x % 2 with
  | 0 =>
    intro _ hdiv
    rw [Nat.add_zero] at hdiv
    have h2 : (2 * q + 1) / 2 = q := by
      rw [Nat.add_comm (2 * q) 1]
      have hb := t03_axiom_a2_shift 1 q 2 (by decide)
      rwa [t02_axiom_a1_small 1 2 (by decide), Nat.zero_add] at hb
    rw [hdiv, h2, Nat.two_mul q]
  | 1 =>
    intro _ hdiv
    have h2 : (2 * q + 1 + 1) / 2 = q + 1 := by
      have hrew : 2 * q + 1 + 1 = 0 + 2 * (q + 1) := by
        rw [Nat.mul_add, Nat.mul_one, Nat.zero_add, Nat.add_assoc]
      rw [hrew]
      have hb : (0 + 2 * (q + 1)) / 2 = q + 1 := by
        rw [t03_axiom_a2_shift 0 (q + 1) 2 (by decide), t02_axiom_a1_small 0 2 (by decide), Nat.zero_add]
      exact hb
    rw [hdiv, h2, Nat.two_mul q]
    ac_rfl
  | r + 2 =>
    intro hm
    exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 2 r))

theorem t07_hermite_a3_d3 (x : Nat) :
    x / 3 + (x + 1) / 3 + (x + 2) / 3 = x := by
  have h1 : x = 3 * (x / 3) + x % 3 := (Nat.div_add_mod x 3).symm
  have hm : x % 3 < 3 := Nat.mod_lt x (by decide)
  generalize hx : x / 3 = q
  rw [hx] at h1
  revert hm h1
  match x % 3 with
  | 0 =>
    intro _ hdiv
    rw [Nat.add_zero] at hdiv
    have hb : (3 * q + 1) / 3 = q := t01_euclid_div_unique _ 3 q (by decide) (Nat.le_add_right _ 1) (by rw [Nat.mul_succ]; exact Nat.add_lt_add_left (by decide : 1 < 3) _)
    have hc : (3 * q + 2) / 3 = q := t01_euclid_div_unique _ 3 q (by decide) (Nat.le_add_right _ 2) (by rw [Nat.mul_succ]; exact Nat.add_lt_add_left (by decide : 2 < 3) _)
    rw [hdiv, hb, hc]
    have h3 : 3 * q = q + q + q := by
      have : (3 : Nat) = 1 + 1 + 1 := rfl
      rw [this, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    rw [h3]
  | 1 =>
    intro _ hdiv
    have hb : (3 * q + 1 + 1) / 3 = q := by
      have h2 : 3 * q + 1 + 1 = 3 * q + 2 := rfl
      rw [h2]
      exact t01_euclid_div_unique _ 3 q (by decide) (Nat.le_add_right _ 2) (by rw [Nat.mul_succ]; exact Nat.add_lt_add_left (by decide : 2 < 3) _)
    have hc : (3 * q + 1 + 2) / 3 = q + 1 := by
      have h3 : 3 * q + 1 + 2 = 3 * (q + 1) := by rw [Nat.mul_succ]
      rw [h3]
      apply t01_euclid_div_unique _ 3 (q + 1) (by decide) (Nat.le_refl _)
      rw [Nat.mul_succ]
      exact Nat.lt_add_of_pos_right (by decide)
    rw [hdiv, hb, hc]
    have h3 : 3 * q + 1 = q + q + (q + 1) := by
      have : (3 : Nat) = 1 + 1 + 1 := rfl
      rw [this, Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.add_assoc]
    rw [h3]
  | 2 =>
    intro _ hdiv
    have hb : (3 * q + 2 + 1) / 3 = q + 1 := by
      have h3 : 3 * q + 2 + 1 = 3 * (q + 1) := by rw [Nat.mul_succ]
      rw [h3]
      apply t01_euclid_div_unique _ 3 (q + 1) (by decide) (Nat.le_refl _)
      rw [Nat.mul_succ]
      exact Nat.lt_add_of_pos_right (by decide)
    have hc : (3 * q + 2 + 2) / 3 = q + 1 := by
      have h4 : 3 * q + 2 + 2 = 3 * (q + 1) + 1 := by rw [Nat.mul_succ]
      rw [h4]
      apply t01_euclid_div_unique _ 3 (q + 1) (by decide) (Nat.le_add_right _ 1)
      rw [Nat.mul_succ]
      exact Nat.add_lt_add_left (by decide : 1 < 3) _
    rw [hdiv, hb, hc]
    have h3 : 3 * q + 2 = q + (q + 1) + (q + 1) := by
      have : (3 : Nat) = 1 + 1 + 1 := rfl
      rw [this, Nat.add_mul, Nat.add_mul, Nat.one_mul]
      ac_rfl
    rw [h3]
  | r + 3 =>
    intro hm
    exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 3 r))

theorem t08_prop_mult_d2 (x d1 : Nat) (hd1 : 1 ≤ d1) :
    x / d1 = x / (d1 * 2) + (x + d1) / (d1 * 2) := by
  have h1 := (t06_hermite_a3_d2 (x / d1)).symm
  have ha : (x / d1) / 2 = x / (d1 * 2) := t04_axiom_a4_compose x d1 2 hd1 (by decide)
  have hb : (x / d1 + 1) / 2 = (x + d1) / (d1 * 2) := by
    have hs : (d1 * 1 + x) / (d1 * 2) = (1 + x / d1) / 2 := t05_prop_divide_factor 1 x d1 2 hd1 (by decide)
    rw [Nat.mul_one, Nat.add_comm d1 x, Nat.add_comm 1 (x / d1)] at hs
    exact hs.symm
  rw [ha, hb] at h1
  exact h1

theorem t09_prop_exchange (x y z d : Nat) (hd : 1 ≤ d) :
    (x + y + (x + z) / d) / (d + 1) = (x + (d * y + z) / (d + 1)) / d := by
  have h1 : x + y + (x + z) / d = (x + z + d * y) / d + x := by
    have hs := (t03_axiom_a2_shift (x + z) y d hd).symm
    rw [← hs]
    ac_rfl
  have h2 : (x + z + d * y) / d + x = ((x + z + d * y) + d * x) / d :=
    (t03_axiom_a2_shift (x + z + d * y) x d hd).symm
  have h3 : ((x + z + d * y) + d * x) / d / (d + 1) =
      ((x + z + d * y) + d * x) / (d * (d + 1)) :=
    t04_axiom_a4_compose _ d (d + 1) hd (Nat.succ_pos d)
  have h4 : (x + z + d * y) + d * x = (d + 1) * x + (d * y + z) := by
    rw [Nat.add_mul, Nat.one_mul]
    ac_rfl
  have h5 : ((d + 1) * x + (d * y + z)) / ((d + 1) * d) =
      (x + (d * y + z) / (d + 1)) / d :=
    t05_prop_divide_factor x (d * y + z) (d + 1) d (Nat.succ_pos d) hd
  rw [h1, h2, h3, h4, Nat.mul_comm d (d + 1), h5]

private theorem key_d2_aux (qx q1 q2 rx r1 r2 : Nat)
    (hmx : rx < 4) (hm1 : r1 < 4) (hm2 : r2 < 4) :
    ((4 * qx + rx + (4 * q1 + r1)) / 2 + (4 * qx + rx + (4 * q2 + r2)) / 2) / 2 =
    (4 * qx + rx + ((4 * q1 + r1) / 2 + (4 * q2 + r2) / 2) / 2 +
      ((4 * q1 + r1 + 1) / 2 + (4 * q2 + r2 + 1) / 2) / 2) / 2 := by
  have hs : ∀ a b c : Nat, (4 * a + 4 * b + c) / 2 = c / 2 + 2 * (a + b) := fun a b c => by
    have ha : 4 * a + 4 * b + c = c + 2 * (2 * (a + b)) := by
      rw [Nat.mul_add 2 a b, Nat.mul_add 2 (2 * a) (2 * b)]
      have h4a : 4 * a = 2 * (2 * a) := by rw [← Nat.mul_assoc]
      have h4b : 4 * b = 2 * (2 * b) := by rw [← Nat.mul_assoc]
      rw [h4a, h4b]
      ac_rfl
    rw [ha]
    exact t03_axiom_a2_shift c (2 * (a + b)) 2 (by decide)
  have hp1 : (4 * qx + rx + (4 * q1 + r1)) / 2 = (rx + r1) / 2 + 2 * (qx + q1) := by
    have : 4 * qx + rx + (4 * q1 + r1) = 4 * qx + 4 * q1 + (rx + r1) := by ac_rfl
    rw [this]; exact hs qx q1 (rx + r1)
  have hp2 : (4 * qx + rx + (4 * q2 + r2)) / 2 = (rx + r2) / 2 + 2 * (qx + q2) := by
    have : 4 * qx + rx + (4 * q2 + r2) = 4 * qx + 4 * q2 + (rx + r2) := by ac_rfl
    rw [this]; exact hs qx q2 (rx + r2)
  have hf : ∀ q r, (4 * q + r) / 2 = r / 2 + 2 * q := fun q r => by
    have : 4 * q + r = r + 2 * (2 * q) := by
      have h4q : 4 * q = 2 * (2 * q) := by rw [← Nat.mul_assoc]
      rw [h4q, Nat.add_comm]
    rw [this]; exact t03_axiom_a2_shift r (2 * q) 2 (by decide)
  have hf1 : ∀ q r, (4 * q + r + 1) / 2 = (r + 1) / 2 + 2 * q := fun q r => by
    rw [Nat.add_assoc]; exact hf q (r + 1)
  have hlhs : ((4 * qx + rx + (4 * q1 + r1)) / 2 + (4 * qx + rx + (4 * q2 + r2)) / 2) / 2 =
      ((rx + r1) / 2 + (rx + r2) / 2) / 2 + (2 * qx + q1 + q2) := by
    rw [hp1, hp2]
    have hsum : (rx + r1) / 2 + 2 * (qx + q1) + ((rx + r2) / 2 + 2 * (qx + q2)) =
        ((rx + r1) / 2 + (rx + r2) / 2) + 2 * (2 * qx + q1 + q2) := by
      rw [Nat.two_mul (qx + q1), Nat.two_mul (qx + q2), Nat.two_mul (2 * qx + q1 + q2), Nat.two_mul qx]
      ac_rfl
    rw [hsum]
    exact t03_axiom_a2_shift _ (2 * qx + q1 + q2) 2 (by decide)
  have hrhs : (4 * qx + rx + ((4 * q1 + r1) / 2 + (4 * q2 + r2) / 2) / 2 +
      ((4 * q1 + r1 + 1) / 2 + (4 * q2 + r2 + 1) / 2) / 2) / 2 =
      (rx + (r1 / 2 + r2 / 2) / 2 + ((r1 + 1) / 2 + (r2 + 1) / 2) / 2) / 2 +
        (2 * qx + q1 + q2) := by
    rw [hf q1 r1, hf q2 r2, hf1 q1 r1, hf1 q2 r2]
    have hmA : (r1 / 2 + 2 * q1 + (r2 / 2 + 2 * q2)) / 2 = (r1 / 2 + r2 / 2) / 2 + (q1 + q2) := by
      have : r1 / 2 + 2 * q1 + (r2 / 2 + 2 * q2) = (r1 / 2 + r2 / 2) + 2 * (q1 + q2) := by
        rw [Nat.mul_add]; ac_rfl
      rw [this]; exact t03_axiom_a2_shift _ (q1 + q2) 2 (by decide)
    have hmB : ((r1 + 1) / 2 + 2 * q1 + ((r2 + 1) / 2 + 2 * q2)) / 2 =
        ((r1 + 1) / 2 + (r2 + 1) / 2) / 2 + (q1 + q2) := by
      have : (r1 + 1) / 2 + 2 * q1 + ((r2 + 1) / 2 + 2 * q2) =
          ((r1 + 1) / 2 + (r2 + 1) / 2) + 2 * (q1 + q2) := by
        rw [Nat.mul_add]; ac_rfl
      rw [this]; exact t03_axiom_a2_shift _ (q1 + q2) 2 (by decide)
    rw [hmA, hmB]
    have hbig : 4 * qx + rx + ((r1 / 2 + r2 / 2) / 2 + (q1 + q2)) +
        (((r1 + 1) / 2 + (r2 + 1) / 2) / 2 + (q1 + q2)) =
        (rx + (r1 / 2 + r2 / 2) / 2 + ((r1 + 1) / 2 + (r2 + 1) / 2) / 2) +
          2 * (2 * qx + q1 + q2) := by
      have h4qx : 4 * qx = qx + qx + qx + qx := by
        have h4 : (4 : Nat) = 1 + 1 + 1 + 1 := rfl
        rw [h4, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul]
      rw [h4qx, Nat.two_mul (2 * qx + q1 + q2), Nat.two_mul qx]
      ac_rfl
    rw [hbig]
    exact t03_axiom_a2_shift _ (2 * qx + q1 + q2) 2 (by decide)
  rw [hlhs, hrhs]
  suffices hfin : ((rx + r1) / 2 + (rx + r2) / 2) / 2 =
      (rx + (r1 / 2 + r2 / 2) / 2 + ((r1 + 1) / 2 + (r2 + 1) / 2) / 2) / 2 by
    rw [hfin]
  revert hmx hm1 hm2
  match rx with
  | a0 + 4 => intro ha; exact absurd ha (Nat.not_lt_of_ge (Nat.le_add_left 4 a0))
  | 0 | 1 | 2 | 3 =>
    match r1 with
    | b0 + 4 => intro _ hb; exact absurd hb (Nat.not_lt_of_ge (Nat.le_add_left 4 b0))
    | 0 | 1 | 2 | 3 =>
      match r2 with
      | c0 + 4 => intro _ _ hc; exact absurd hc (Nat.not_lt_of_ge (Nat.le_add_left 4 c0))
      | 0 | 1 | 2 | 3 => intros; decide

private theorem subst_key_rhs (y1 y2 y1' y2' x x' : Nat)
    (hx : x = x') (h1 : y1 = y1') (h2 : y2 = y2') :
    ((x + y1) / 2 + (x + y2) / 2) / 2 =
    (x + (y1 / 2 + y2 / 2) / 2 + ((y1 + 1) / 2 + (y2 + 1) / 2) / 2) / 2 →
    ((x' + y1') / 2 + (x' + y2') / 2) / 2 =
    (x' + (y1' / 2 + y2' / 2) / 2 + ((y1' + 1) / 2 + (y2' + 1) / 2) / 2) / 2 := by
  subst hx; subst h1; subst h2; exact id

theorem t10_key_identity_d2_2 (x y1 y2 : Nat) :
    ((x + y1) / 2 + (x + y2) / 2) / 2 =
    (x + (y1 / 2 + y2 / 2) / 2 + ((y1 + 1) / 2 + (y2 + 1) / 2) / 2) / 2 := by
  have hx := (Nat.div_add_mod x 4).symm
  have h1 := (Nat.div_add_mod y1 4).symm
  have h2 := (Nat.div_add_mod y2 4).symm
  have hmx := Nat.mod_lt x (by decide : 0 < 4)
  have hm1 := Nat.mod_lt y1 (by decide : 0 < 4)
  have hm2 := Nat.mod_lt y2 (by decide : 0 < 4)
  have haux := key_d2_aux (x / 4) (y1 / 4) (y2 / 4) (x % 4) (y1 % 4) (y2 % 4) hmx hm1 hm2
  exact subst_key_rhs (4 * (y1 / 4) + y1 % 4) (4 * (y2 / 4) + y2 % 4) y1 y2
    (4 * (x / 4) + x % 4) x hx.symm h1.symm h2.symm haux

theorem t11_ramanujan_1918_identity (n : Nat) :
    n / 3 + (n + 2) / 6 + (n + 4) / 6 = n / 2 + (n + 3) / 6 := by
  have hn := (Nat.div_add_mod n 6).symm
  have hm : n % 6 < 6 := Nat.mod_lt n (by decide)
  generalize n / 6 = q at hn
  generalize n % 6 = r at hn hm
  conv => lhs; lhs; lhs; rw [hn]
  conv => lhs; lhs; rhs; lhs; rw [hn]
  conv => lhs; rhs; lhs; rw [hn]
  conv => rhs; lhs; rw [hn]
  conv => rhs; rhs; lhs; rw [hn]
  have hd3 : (6 * q + r) / 3 = r / 3 + 2 * q := by
    have : 6 * q + r = r + 3 * (2 * q) := by
      have h6 : (6 : Nat) = 3 * 2 := rfl
      rw [h6, Nat.mul_assoc 3 2 q, Nat.add_comm]
    rw [this]; exact t03_axiom_a2_shift r (2 * q) 3 (by decide)
  have hd2 : (6 * q + r) / 2 = r / 2 + 3 * q := by
    have : 6 * q + r = r + 2 * (3 * q) := by
      have h6 : (6 : Nat) = 2 * 3 := rfl
      rw [h6, Nat.mul_assoc 2 3 q, Nat.add_comm]
    rw [this]; exact t03_axiom_a2_shift r (3 * q) 2 (by decide)
  have hd6 : ∀ k : Nat, (6 * q + r + k) / 6 = (r + k) / 6 + q := fun k => by
    have : 6 * q + r + k = (r + k) + 6 * q := by ac_rfl
    rw [this]; exact t03_axiom_a2_shift (r + k) q 6 (by decide)
  rw [hd3, hd2, hd6 2, hd6 4, hd6 3]
  have hl : r / 3 + 2 * q + ((r + 2) / 6 + q) + ((r + 4) / 6 + q) =
      4 * q + (r / 3 + (r + 2) / 6 + (r + 4) / 6) := by
    have h4 : 2 * q + q + q = 4 * q := by
      have : (4 : Nat) = 2 + 1 + 1 := rfl
      rw [this, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    rw [← h4]
    ac_rfl
  have hr : r / 2 + 3 * q + ((r + 3) / 6 + q) =
      4 * q + (r / 2 + (r + 3) / 6) := by
    have h4 : 3 * q + q = 4 * q := by
      have : (4 : Nat) = 3 + 1 := rfl
      rw [this, Nat.add_mul, Nat.one_mul]
    rw [← h4]
    ac_rfl
  rw [hl, hr]
  suffices hfin : r / 3 + (r + 2) / 6 + (r + 4) / 6 = r / 2 + (r + 3) / 6 by
    rw [hfin]
  match r with
  | k + 6 => exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 6 k))
  | 0 | 1 | 2 | 3 | 4 | 5 => decide

theorem t12_normal_form_example_eq1 (x y : Nat) :
    (x + y / 3 + (y + 2) / 3) / 3 + (x + 2 * ((y + 1) / 3)) / 3 =
    (x + y / 3 + (y + 1) / 3) / 3 + (x + (y + 1) / 3 + (y + 2) / 3) / 3 := by
  have hy := (Nat.div_add_mod y 3).symm
  have hm : y % 3 < 3 := Nat.mod_lt y (by decide)
  have hs0 : (3 * (y / 3) + y % 3) / 3 = (y % 3) / 3 + y / 3 := by
    rw [Nat.add_comm]; exact t03_axiom_a2_shift (y % 3) (y / 3) 3 (by decide)
  have hs1 : (3 * (y / 3) + y % 3 + 1) / 3 = (y % 3 + 1) / 3 + y / 3 := by
    have : 3 * (y / 3) + y % 3 + 1 = (y % 3 + 1) + 3 * (y / 3) := by ac_rfl
    rw [this]; exact t03_axiom_a2_shift (y % 3 + 1) (y / 3) 3 (by decide)
  have hs2 : (3 * (y / 3) + y % 3 + 2) / 3 = (y % 3 + 2) / 3 + y / 3 := by
    have : 3 * (y / 3) + y % 3 + 2 = (y % 3 + 2) + 3 * (y / 3) := by ac_rfl
    rw [this]; exact t03_axiom_a2_shift (y % 3 + 2) (y / 3) 3 (by decide)
  have hw0 : y / 3 = (y % 3) / 3 + y / 3 := by
    conv => lhs; lhs; rw [hy]
    exact hs0
  have hw1 : (y + 1) / 3 = (y % 3 + 1) / 3 + y / 3 := by
    conv => lhs; lhs; lhs; rw [hy]
    exact hs1
  have hw2 : (y + 2) / 3 = (y % 3 + 2) / 3 + y / 3 := by
    conv => lhs; lhs; lhs; rw [hy]
    exact hs2
  rw [hw0, hw1, hw2]
  generalize y / 3 = q
  generalize y % 3 = r at hm
  have h2q : 2 * ((r + 1) / 3 + q) = 2 * ((r + 1) / 3) + (q + q) := by
    rw [Nat.mul_add, Nat.two_mul q]
  rw [h2q]
  have hl1 : x + (r / 3 + q) + ((r + 2) / 3 + q) = (x + q + q) + (r / 3 + (r + 2) / 3) := by ac_rfl
  have hl2 : x + (2 * ((r + 1) / 3) + (q + q)) = (x + q + q) + 2 * ((r + 1) / 3) := by ac_rfl
  have hr1 : x + (r / 3 + q) + ((r + 1) / 3 + q) = (x + q + q) + (r / 3 + (r + 1) / 3) := by ac_rfl
  have hr2 : x + ((r + 1) / 3 + q) + ((r + 2) / 3 + q) = (x + q + q) + ((r + 1) / 3 + (r + 2) / 3) := by ac_rfl
  rw [hl1, hl2, hr1, hr2]
  generalize x + q + q = u
  match r with
  | k + 3 => exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 3 k))
  | 0 => rfl
  | 1 =>
    have h01 : u + (1 / 3 + (1 + 2) / 3) = u + 1 := rfl
    have h02 : u + 2 * ((1 + 1) / 3) = u + 0 := rfl
    have h03 : u + (1 / 3 + (1 + 1) / 3) = u + 0 := rfl
    have h04 : u + ((1 + 1) / 3 + (1 + 2) / 3) = u + 1 := rfl
    rw [h01, h02, h03, h04, Nat.add_comm]
  | 2 =>
    have h21 : u + (2 / 3 + (2 + 2) / 3) = u + 1 := rfl
    have h22 : u + 2 * ((2 + 1) / 3) = u + 2 := rfl
    have h23 : u + (2 / 3 + (2 + 1) / 3) = u + 1 := rfl
    have h24 : u + ((2 + 1) / 3 + (2 + 2) / 3) = u + 2 := rfl
    rw [h21, h22, h23, h24]

theorem t13_nf_periodicity_step (x f d : Nat) (hd : 1 ≤ d) :
    (x + d + f) / d = (x + f) / d + 1 := by
  have : x + d + f = (x + f) + d * 1 := by rw [Nat.mul_one]; ac_rfl
  rw [this]
  exact t03_axiom_a2_shift (x + f) 1 d hd

theorem t14_lem_distinct_k0 (k s d : Nat) (hs : s < d) :
    k + s / d = k := by
  rw [t02_axiom_a1_small s d hs, Nat.add_zero]

theorem t15_lem_distinct_period_dvd (d p : Nat) (_hp : 1 ≤ p) (hrem : d % p = 0) :
    p ∣ d := by
  refine ⟨d / p, ?_⟩
  have h := (Nat.div_add_mod d p).symm
  rwa [hrem, Nat.add_zero] at h

theorem t16_lem_ex_red_eq_iff (a b : Nat) :
    a = b ↔ a / (1 + b) + b / (1 + a) = 0 := by
  constructor
  · intro heq
    subst heq
    have ha : a < 1 + a := Nat.lt_of_lt_of_le (Nat.lt_succ_self a) (Nat.add_comm 1 a ▸ Nat.le_refl _)
    rw [t02_axiom_a1_small a (1 + a) ha, Nat.add_zero]
  · intro hsum
    cases Nat.lt_or_ge a b with
    | inl hlt =>
      have hb : 1 + a ≤ b := by rw [Nat.add_comm 1 a]; exact hlt
      have hpos : 1 ≤ b / (1 + a) := by
        have hp : 0 < 1 + a := Nat.add_comm 1 a ▸ Nat.succ_pos a
        exact Nat.div_pos hb hp
      have hbad : 1 ≤ a / (1 + b) + b / (1 + a) := Nat.le_trans hpos (Nat.le_add_left _ _)
      rw [hsum] at hbad
      exact absurd hbad (by decide)
    | inr hge =>
      cases Nat.eq_or_lt_of_le hge with
      | inl heq => exact heq.symm
      | inr hgt =>
        have ha : 1 + b ≤ a := by rw [Nat.add_comm 1 b]; exact hgt
        have hpos : 1 ≤ a / (1 + b) := by
          have hp : 0 < 1 + b := Nat.add_comm 1 b ▸ Nat.succ_pos b
          exact Nat.div_pos ha hp
        have hbad : 1 ≤ a / (1 + b) + b / (1 + a) := Nat.le_trans hpos (Nat.le_add_right _ _)
        rw [hsum] at hbad
        exact absurd hbad (by decide)

theorem t17_lem_ex_red_indicator (a b : Nat) :
    a = b ↔ 1 / (1 + (a / (1 + b) + b / (1 + a))) = 1 := by
  constructor
  · intro heq
    have hz := (t16_lem_ex_red_eq_iff a b).mp heq
    rw [hz]
  · intro hind
    cases hc : a / (1 + b) + b / (1 + a) with
    | zero => exact (t16_lem_ex_red_eq_iff a b).mpr hc
    | succ k =>
      have hlt : 1 < 1 + (k + 1) := by
        have h2 : 2 ≤ 1 + (k + 1) := by
          rw [Nat.add_comm 1 (k + 1), Nat.add_assoc]
          exact Nat.le_add_left 2 k
        exact Nat.lt_of_lt_of_le (by decide : 1 < 2) h2
      rw [hc] at hind
      rw [t02_axiom_a1_small 1 (1 + (k + 1)) hlt] at hind
      exact absurd hind (by decide)

theorem t18_lem_mult_def_mp (n x y : Nat) (heq : n = x * y) :
    y = (n + y) / (1 + x) ∧ y = (n + y + x) / (1 + x) := by
  have hx1 : 1 ≤ 1 + x := Nat.le_add_right 1 x
  have hm : (1 + x) * y = n + y := by
    calc
      (1 + x) * y = 1 * y + x * y := Nat.add_mul 1 x y
      _ = y + n := by rw [Nat.one_mul, ← heq]
      _ = n + y := Nat.add_comm y n
  constructor
  · symm
    apply t01_euclid_div_unique (n + y) (1 + x) y hx1 (Nat.le_of_eq hm)
    rw [Nat.mul_succ, hm]
    exact Nat.lt_add_of_pos_right (Nat.lt_of_lt_of_le (by decide : 0 < 1) hx1)
  · symm
    apply t01_euclid_div_unique (n + y + x) (1 + x) y hx1 (hm ▸ Nat.le_add_right (n + y) x)
    rw [Nat.mul_succ, hm]
    have hxlt : n + y + x < n + y + (1 + x) := by
      apply Nat.add_lt_add_left
      rw [Nat.add_comm 1 x]
      exact Nat.lt_succ_self x
    exact hxlt

theorem t19_lem_mult_def_mpr (n x y : Nat)
    (h1 : y = (n + y) / (1 + x)) (h2 : y = (n + y + x) / (1 + x)) :
    n = x * y := by
  have hxpos : 0 < 1 + x := Nat.add_comm 1 x ▸ Nat.succ_pos x
  have hdiv1 := (Nat.div_add_mod (n + y) (1 + x)).symm
  rw [← h1] at hdiv1
  have hlo : (1 + x) * y ≤ n + y := by
    conv => rhs; rw [hdiv1]
    exact Nat.le_add_right _ _
  have hxy_le : x * y ≤ n := by
    have ha : x * y + y = (1 + x) * y := by
      calc
        x * y + y = x * y + 1 * y := by rw [Nat.one_mul]
        _ = (x + 1) * y := (Nat.add_mul x 1 y).symm
        _ = (1 + x) * y := by rw [Nat.add_comm x 1]
    exact Nat.le_of_add_le_add_right (ha ▸ hlo)
  have hdiv2 := (Nat.div_add_mod (n + y + x) (1 + x)).symm
  have hmod2 : (n + y + x) % (1 + x) < 1 + x := Nat.mod_lt _ hxpos
  rw [← h2] at hdiv2
  have hhi : n + y + x < (1 + x) * (y + 1) := by
    calc
      n + y + x = (1 + x) * y + (n + y + x) % (1 + x) := hdiv2
      _ < (1 + x) * y + (1 + x) := Nat.add_lt_add_left hmod2 _
      _ = (1 + x) * (y + 1) := (Nat.mul_succ (1 + x) y).symm
  have hrhs : (1 + x) * (y + 1) = x * y + y + x + 1 := by
    rw [Nat.mul_succ, Nat.add_mul, Nat.one_mul, Nat.mul_comm x y]
    ac_rfl
  rw [hrhs] at hhi
  have hn_lt : n < x * y + 1 := by
    have hx : n + (y + x) < (x * y + 1) + (y + x) := by
      have ha : n + (y + x) = n + y + x := (Nat.add_assoc n y x).symm
      have hb : (x * y + 1) + (y + x) = x * y + y + x + 1 := by ac_rfl
      rw [ha, hb]
      exact hhi
    exact Nat.lt_of_add_lt_add_right hx
  exact Nat.le_antisymm (Nat.le_of_lt_succ hn_lt) hxy_le

theorem t20_lem_mult_def_iff (n x y : Nat) :
    n = x * y ↔ y = (n + y) / (1 + x) ∧ y = (n + y + x) / (1 + x) :=
  ⟨t18_lem_mult_def_mp n x y, fun ⟨h1, h2⟩ => t19_lem_mult_def_mpr n x y h1 h2⟩

end FloorDivisionLogic
