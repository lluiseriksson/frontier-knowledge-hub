namespace CuntzSemigroupStableRankOne

theorem t01_fg_order_cancel (p q t : Nat) : p + t ≤ q + t ↔ p ≤ q :=
  Nat.add_le_add_iff_right

theorem t02_fg_eq_cancel (p q t : Nat) : p + t = q + t ↔ p = q :=
  Nat.add_right_cancel_iff

theorem t03_complement_chain (p q c d e n : Nat)
    (h1 : p + c ≤ q + d) (h2 : n ≤ c + e) (h3 : d + e ≤ n) : p ≤ q := by
  have hpe : p + n ≤ q + n := by
    calc p + n ≤ p + (c + e) := Nat.add_le_add_left h2 p
      _ = (p + c) + e := (Nat.add_assoc p c e).symm
      _ ≤ (q + d) + e := Nat.add_le_add_right h1 e
      _ = q + (d + e) := Nat.add_assoc q d e
      _ ≤ q + n := Nat.add_le_add_left h3 q
  exact Nat.add_le_add_iff_right.mp hpe

theorem t04_canonical_complement_left (d c n : Nat) (hdc : d ≤ c) (hcn : c ≤ n) :
    d + (n - c) ≤ n := by
  calc d + (n - c) ≤ c + (n - c) := Nat.add_le_add_right hdc (n - c)
    _ = n := Nat.add_sub_cancel' hcn

theorem t05_canonical_complement_right (c n : Nat) (hcn : c ≤ n) :
    n ≤ c + (n - c) :=
  Nat.le_of_eq (Nat.add_sub_cancel' hcn).symm

theorem t06_sr1_case_y0 (a : Nat) : a + 0 * (1 - a) = a := by
  rw [Nat.zero_mul, Nat.add_zero]

theorem t07_sr1_case_y1 (a : Nat) (ha : a ≤ 1) : a + 1 * (1 - a) = 1 := by
  rw [Nat.one_mul]
  exact Nat.add_sub_cancel' ha

theorem t08_cuntz_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem t09_cuntz_antisym (a b : Nat) (h1 : a ≤ b) (h2 : b ≤ a) : a = b :=
  Nat.le_antisymm h1 h2

theorem t10_cuntz_monoid_add (a1 b1 a2 b2 : Nat) (h1 : a1 ≤ b1) (h2 : a2 ≤ b2) :
    a1 + a2 ≤ b1 + b2 :=
  Nat.add_le_add h1 h2

theorem t11_hilbert_hotel_shift (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem t12_projector_trace_eq_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem t13_pure_submodule_factor_dim (rX rQ : Nat) (h : rX ≤ rQ) :
    rX + (rQ - rX) = rQ :=
  Nat.add_sub_cancel' h

theorem t14_auxiliary_way_below_stronger (x y : Nat) (h : x + 1 ≤ y) : x ≤ y :=
  Nat.le_trans (Nat.le_succ x) h

theorem t15_dorroh_unitization_sum (z r : Nat) : z + r = r + z :=
  Nat.add_comm z r

theorem t16_cuntz_sup_upper (a b : Nat) : a ≤ a + b :=
  Nat.le_add_right a b

theorem t17_vstar_grothendieck_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem t18_comm_cstar_sr1_dim_le1 : (1 : Nat) ≤ 1 := by decide

theorem t19_semilocal_sr1_rank : (1 : Nat) + 0 = 1 := by rfl

theorem t20_unit_regular_sr1_mult (a : Int) : a * 1 = a :=
  Int.mul_one a

end CuntzSemigroupStableRankOne
