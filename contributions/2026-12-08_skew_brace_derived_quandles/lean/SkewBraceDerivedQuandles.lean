namespace SkewBraceDerivedQuandles

def affineEll (c a : Nat) : Nat := 1 + c * a

def stdBraceMul (c a b : Nat) : Nat := a + b + c * a * b

def alexanderQuandleOp (n m x y : Nat) : Nat :=
  (m * x + (n + 1 - m % n) * y) % n

theorem affine_ell_gfe_nat (c a b : Nat) :
    affineEll c (a + affineEll c a * b) = affineEll c a * affineEll c b := by
  unfold affineEll
  rw [Nat.mul_add (1 + c * a) 1 (c * b), Nat.mul_one]
  rw [Nat.mul_add c a ((1 + c * a) * b)]
  rw [← Nat.mul_assoc c (1 + c * a) b, Nat.mul_comm c (1 + c * a)]
  rw [Nat.mul_assoc (1 + c * a) c b]
  rw [← Nat.add_assoc 1 (c * a) ((1 + c * a) * (c * b))]

theorem affine_ell_gfe_mod (n c a b : Nat) :
    affineEll c ((a + affineEll c a * b) % n) % n =
      (affineEll c a * affineEll c b) % n := by
  have h : affineEll c ((a + affineEll c a * b) % n) % n =
      affineEll c (a + affineEll c a * b) % n := by
    unfold affineEll
    rw [Nat.add_mod, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
  rw [h, affine_ell_gfe_nat]

theorem affine_ell_z_def_identity (c a z : Nat) :
    (affineEll c a - 1) * z = (c * z) * a := by
  unfold affineEll
  rw [Nat.add_comm 1 (c * a), Nat.add_sub_cancel]
  rw [Nat.mul_right_comm c a z]

theorem std_brace_left_distrib_nat (c a b d : Nat) :
    stdBraceMul c a (b + d) + a = stdBraceMul c a b + stdBraceMul c a d := by
  unfold stdBraceMul
  rw [Nat.mul_add (c * a) b d]
  have h1 : a + (b + d) + (c * a * b + c * a * d) + a =
      (a + b + c * a * b) + (d + c * a * d + a) := by
    rw [← Nat.add_assoc a b d]
    rw [Nat.add_assoc (a + b) d (c * a * b + c * a * d)]
    rw [Nat.add_comm d (c * a * b + c * a * d)]
    rw [← Nat.add_assoc (a + b) (c * a * b + c * a * d) d]
    rw [← Nat.add_assoc (a + b) (c * a * b) (c * a * d)]
    rw [Nat.add_assoc (a + b + c * a * b) (c * a * d) d]
    rw [Nat.add_comm (c * a * d) d]
    rw [Nat.add_assoc (a + b + c * a * b) (d + c * a * d) a]
  rw [h1]
  have h2 : d + c * a * d + a = a + d + c * a * d := by
    rw [Nat.add_comm (d + c * a * d) a, Nat.add_assoc a d (c * a * d)]
  rw [h2]

theorem std_brace_assoc_nat (c a b d : Nat) :
    stdBraceMul c (stdBraceMul c a b) d = stdBraceMul c a (stdBraceMul c b d) := by
  unfold stdBraceMul
  rw [Nat.mul_add c (a + b) (c * a * b), Nat.mul_add c a b]
  rw [Nat.add_mul (c * a + c * b) (c * (c * a * b)) d]
  rw [Nat.add_mul (c * a) (c * b) d]
  rw [Nat.mul_add (c * a) (b + d) (c * b * d), Nat.mul_add (c * a) b d]
  have hc : c * (c * a * b) * d = c * a * (c * b * d) := by
    rw [Nat.mul_assoc c (c * a * b) d, Nat.mul_assoc (c * a) b d]
    rw [← Nat.mul_assoc c (c * a) (b * d), Nat.mul_comm c (c * a)]
    rw [Nat.mul_assoc (c * a) c (b * d), ← Nat.mul_assoc c b d]
  have hleft : (a + b + c * a * b) + d + (c * a * d + c * b * d + c * (c * a * b) * d) =
      a + (b + d + c * b * d) + (c * a * b + c * a * d + c * a * (c * b * d)) := by
    rw [hc]
    have hL1 : a + b + c * a * b + d = a + b + d + c * a * b := by
      rw [Nat.add_assoc (a + b) (c * a * b) d, Nat.add_comm (c * a * b) d,
          ← Nat.add_assoc (a + b) d (c * a * b)]
    rw [hL1]
    rw [Nat.add_assoc (a + b + d) (c * a * b) (c * a * d + c * b * d + c * a * (c * b * d))]
    rw [Nat.add_assoc a b d]
    rw [Nat.add_comm (c * a * d) (c * b * d)]
    rw [Nat.add_assoc (c * b * d) (c * a * d) (c * a * (c * b * d))]
    rw [← Nat.add_assoc (c * a * b) (c * b * d) (c * a * d + c * a * (c * b * d))]
    rw [Nat.add_comm (c * a * b) (c * b * d)]
    rw [Nat.add_assoc (c * b * d) (c * a * b) (c * a * d + c * a * (c * b * d))]
    rw [← Nat.add_assoc (c * a * b) (c * a * d) (c * a * (c * b * d))]
    rw [← Nat.add_assoc (a + (b + d)) (c * b * d) ((c * a * b + c * a * d) + c * a * (c * b * d))]
    rw [Nat.add_assoc a (b + d) (c * b * d)]
  exact hleft

theorem std_brace_right_unit (c a : Nat) :
    stdBraceMul c a 0 = a := by
  unfold stdBraceMul
  rw [Nat.add_zero, Nat.mul_zero, Nat.add_zero]

theorem std_brace_left_unit (c b : Nat) :
    stdBraceMul c 0 b = b := by
  unfold stdBraceMul
  rw [Nat.zero_add, Nat.mul_zero, Nat.zero_mul, Nat.add_zero]

theorem alexander_quandle_idempotent (n m x : Nat) (hm : m < n) (hx : x < n) :
    alexanderQuandleOp n m x x = x := by
  unfold alexanderQuandleOp
  rw [Nat.mod_eq_of_lt hm, ← Nat.add_mul]
  have hs : m + (n + 1 - m) = n + 1 := by
    have hmn : m <= n + 1 := Nat.le_trans (Nat.le_of_lt hm) (Nat.le_succ n)
    rw [Nat.add_sub_cancel' hmn]
  rw [hs, Nat.add_mul, Nat.one_mul, Nat.mul_comm n x]
  rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod]
  exact Nat.mod_eq_of_lt hx

theorem alexander_quandle_q_4_3_self_distrib :
    alexanderQuandleOp 4 3 (alexanderQuandleOp 4 3 1 2) 3 =
    alexanderQuandleOp 4 3 (alexanderQuandleOp 4 3 1 3) (alexanderQuandleOp 4 3 2 3) := by decide

theorem alexander_quandle_q_8_5_self_distrib :
    alexanderQuandleOp 8 5 (alexanderQuandleOp 8 5 3 6) 7 =
    alexanderQuandleOp 8 5 (alexanderQuandleOp 8 5 3 7) (alexanderQuandleOp 8 5 6 7) := by decide

theorem skb4_2_involution_c2 :
    stdBraceMul 2 1 1 % 4 = 0 /\ stdBraceMul 2 2 2 % 4 = 0 /\ stdBraceMul 2 3 3 % 4 = 0 := by decide

theorem skb4_2_derived_quandle_values :
    alexanderQuandleOp 4 3 0 1 = 2 /\ alexanderQuandleOp 4 3 1 0 = 3 /\
    alexanderQuandleOp 4 3 2 1 = 0 /\ alexanderQuandleOp 4 1 2 1 = 2 := by decide

theorem skb8_5_powers_of_1_c2 :
    stdBraceMul 2 1 1 % 8 = 4 /\ stdBraceMul 2 4 1 % 8 = 5 /\
    stdBraceMul 2 5 1 % 8 = 0 := by decide

theorem ex12_7_noncyclic_c6_involution :
    stdBraceMul 6 6 6 % 12 = 0 /\ stdBraceMul 6 1 1 % 12 = 8 /\
    stdBraceMul 6 8 1 % 12 = 9 := by decide

theorem prop_multgroup_mid_involution (k c : Nat) (hc : c % 2 = 0) :
    stdBraceMul c (2 * k) (2 * k) % (4 * k) = 0 := by
  unfold stdBraceMul
  have hc2 : 2 ∣ c := Nat.dvd_of_mod_eq_zero hc
  rcases hc2 with ⟨q, hq⟩
  rw [hq]
  have h1 : 2 * k + 2 * k = 4 * k := by
    rw [← Nat.add_mul]
  have h2 : 2 * q * (2 * k) * (2 * k) = (4 * k) * (2 * q * k) := by
    rw [Nat.mul_assoc (2 * q) (2 * k) (2 * k)]
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_left_comm k 2 k, ← Nat.mul_assoc 2 2 (k * k)]
    rw [← Nat.mul_assoc 4 k k, Nat.mul_left_comm (2 * q) (4 * k) k]
  rw [h1, h2, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mul_mod_right, Nat.zero_mod]

theorem phi_z_std_evaluation (c z a : Nat) :
    stdBraceMul c a z = z + (1 + c * z) * a := by
  unfold stdBraceMul
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_right_comm c a z]
  rw [Nat.add_comm a z, Nat.add_assoc z a (c * z * a)]

theorem stabilizer_kz_unit_closure (n z u v : Nat)
    (hu : (u * z) % n = z % n) (hv : (v * z) % n = z % n) :
    ((u * v) * z) % n = z % n := by
  rw [Nat.mul_assoc u v z]
  rw [Nat.mul_mod, hv, ← Nat.mul_mod]
  exact hu

theorem non_generator_m_period (c n z : Nat) :
    (1 + c * (z + n)) % n = (1 + c * z) % n := by
  rw [Nat.mul_add, ← Nat.add_assoc 1 (c * z) (c * n)]
  rw [Nat.add_mod, Nat.mul_mod_left, Nat.add_zero, Nat.mod_mod]

theorem quandle_bijective_shift_count (n : Nat) (hn : 1 <= n) :
    n - 1 + 1 = n := Nat.sub_add_cancel hn

theorem noncyclic_double_half_match (k : Nat) :
    2 * (2 * k) = 4 * k := by
  rw [← Nat.mul_assoc]

end SkewBraceDerivedQuandles
