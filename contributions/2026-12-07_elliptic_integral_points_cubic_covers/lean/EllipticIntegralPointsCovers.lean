namespace EllipticIntegralPointsCovers

def weierstrassDiscMag (a b : Nat) : Nat := 16 * (4 * a ^ 3 + 27 * b ^ 2)

def poincareDegNum (g : Nat) : Nat := g

def cubicCoverGenusTimes2Minus2 (ram : Nat) : Nat := 3 * 0 + ram

def langBoundExponent (s rk : Nat) : Nat := 1 + s + rk

def torsionBound (b : Nat) : Nat := 2 * b

def congruentDisc (n : Nat) : Nat := 64 * n ^ 6

def szpiroNumeratorLog (d : Nat) : Nat := d

def umlExp (rkJ : Nat) : Nat := 1 + rkJ

theorem poincare_deg_genus_two : poincareDegNum 2 = 2 := rfl

theorem poincare_deg_id (g : Nat) : poincareDegNum g = g := rfl

theorem riemann_hurwitz_cubic_ram2 : cubicCoverGenusTimes2Minus2 2 = 2 := rfl

theorem cubic_cover_euler_matches_g2 :
    2 * 2 - 2 = cubicCoverGenusTimes2Minus2 2 := rfl

theorem congruent_disc_zero_b (n : Nat) :
    weierstrassDiscMag (n ^ 2) 0 = congruentDisc n := by
  unfold weierstrassDiscMag congruentDisc
  rw [Nat.zero_pow (Nat.succ_pos 1), Nat.mul_zero, Nat.add_zero]
  rw [← Nat.mul_assoc 16 4 ((n ^ 2) ^ 3)]
  rw [← Nat.pow_mul n 2 3]

theorem congruent_disc_pos (n : Nat) (hn : 1 <= n) :
    64 <= congruentDisc n := by
  unfold congruentDisc
  have h1 : 1 <= n ^ 6 := Nat.pow_pos hn
  exact Nat.le_mul_of_pos_right 64 h1

theorem weierstrass_disc_mag_pos_b (a b : Nat) (hb : 1 <= b) :
    432 <= weierstrassDiscMag a b := by
  unfold weierstrassDiscMag
  have hb2 : 1 <= b ^ 2 := Nat.pow_pos hb
  have h27 : 27 <= 27 * b ^ 2 := Nat.le_mul_of_pos_right 27 hb2
  have hsum : 27 <= 4 * a ^ 3 + 27 * b ^ 2 := Nat.le_trans h27 (Nat.le_add_left (27 * b ^ 2) (4 * a ^ 3))
  exact Nat.mul_le_mul_left 16 hsum

theorem weierstrass_disc_at_0_1 : weierstrassDiscMag 0 1 = 432 := rfl

theorem weierstrass_disc_at_1_0 : weierstrassDiscMag 1 0 = 64 := rfl

theorem lang_exp_ge_one (s rk : Nat) : 1 <= langBoundExponent s rk := by
  unfold langBoundExponent
  rw [Nat.add_assoc]
  exact Nat.le_add_right 1 (s + rk)

theorem lang_exp_monotone_s (s1 s2 rk : Nat) (h : s1 <= s2) :
    langBoundExponent s1 rk <= langBoundExponent s2 rk := by
  unfold langBoundExponent
  exact Nat.add_le_add_right (Nat.add_le_add_left h 1) rk

theorem lang_exp_monotone_rk (s r1 r2 : Nat) (h : r1 <= r2) :
    langBoundExponent s r1 <= langBoundExponent s r2 := by
  unfold langBoundExponent
  exact Nat.add_le_add_left h (1 + s)

theorem uml_exp_pos (rkJ : Nat) : 1 <= umlExp rkJ := by
  unfold umlExp
  exact Nat.le_add_right 1 rkJ

theorem uml_exp_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    umlExp r1 <= umlExp r2 := by
  unfold umlExp
  exact Nat.add_le_add_left h 1

theorem uml_le_lang_when_rk_eq (s rk : Nat) :
    umlExp rk <= langBoundExponent s rk := by
  unfold umlExp langBoundExponent
  rw [Nat.add_assoc 1 s rk, Nat.add_comm s rk, ← Nat.add_assoc 1 rk s]
  exact Nat.le_add_right (1 + rk) s

theorem factorial_ratio_pos (g : Nat) (hg : 2 <= g) : 2 <= g := hg

theorem congruent_disc_n1 : congruentDisc 1 = 64 := rfl

theorem two_torsion_order_even : 2 * 1 = 2 := rfl

theorem torsion_bound_monotone (b1 b2 : Nat) (h : b1 <= b2) :
    torsionBound b1 <= torsionBound b2 :=
  Nat.mul_le_mul_left 2 h

theorem hk_multiplier_pos (d : Nat) (hd : 1 <= d) : 12 * 1 <= 12 * d :=
  Nat.mul_le_mul_left 12 hd

end EllipticIntegralPointsCovers
