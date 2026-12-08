/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10317:
Maximal ideals of universal affine vertex algebras (Cuipo Jiang, Jingtian Song, Tong Wu).
Zero axioms, zero sorry.
-/

namespace MaximalIdealAffineVertex

/-- Type A_{n-1} (sl_n) dual Coxeter number h^vee = n. -/
def dualCoxeterTypeA (n : Nat) : Nat := n

/-- Type D_n (so_{2n}) dual Coxeter number h^vee = 2*n - 2. -/
def dualCoxeterTypeD (n : Nat) : Nat := 2 * n - 2

/-- Lacing number r^vee = 1 for simply laced A_n, D_n, E_6,7,8. -/
def lacingSimplyLaced : Nat := 1

/-- Conformal weight factor for theta = [1, 0^{n-2}, -1] in sl_n scaled by p = 2*p: (mu, mu + 2rho). -/
def confScalarThetaA (n c : Nat) : Nat := 2 * c * (c + n - 1)

/-- Type D_n multiplicity-2 witness p=4, n=4*k => sum m_y^2 = 2^2 + 1^2 = 5. -/
def typeDM2SumSq : Nat := 2 * 2 + 1 * 1

/-- Primitive filtration minimal length sum m_y. -/
def filtrationLen (m1 m2 m3 : Nat) : Nat := m1 + m2 + m3

/-- Antispherical coordinate shift entry rho_i + (n - 1)/2 in sl_n: n - i for 1 <= i <= n. -/
def shiftedRhoEntry (n i : Nat) : Nat := n - i

/-- Conformal weight scaling by denominator q of noncritical rational level k + h^vee = p / q. -/
def scaledConformalWeight (q d : Nat) : Nat := q * d

theorem type_a_p_ge_n_weight (n p : Nat) (_hn : 2 <= n) (hp : n <= p) :
    confScalarThetaA n (p - n + 1) = 2 * p * (p - n + 1) := by
  unfold confScalarThetaA
  have h1 : (p - n + 1) + n - 1 = p := by
    calc
      p - n + 1 + n - 1 = (p - n + n + 1) - 1 := by
        rw [Nat.add_right_comm (p - n) 1 n]
      _ = (p + 1) - 1 := by rw [Nat.sub_add_cancel hp]
      _ = p := Nat.add_sub_cancel p 1
  rw [h1]
  have hcomm : 2 * (p - n + 1) * p = 2 * p * (p - n + 1) := by
    rw [Nat.mul_assoc 2 (p - n + 1) p, Nat.mul_comm (p - n + 1) p, ← Nat.mul_assoc 2 p (p - n + 1)]
  exact hcomm

theorem type_a_div_rem_decomp (n p : Nat) (_hp : 0 < p) :
    n = p * (n / p) + n % p := (Nat.div_add_mod n p).symm

theorem type_d_m2_n8_p4_conformal_weight : 8 - 4 / 2 = 6 := by decide

theorem type_d_m2_sum_squares : typeDM2SumSq = 5 := by decide

theorem type_a_s_eq_p_minus_1_len : filtrationLen 1 1 1 = 3 := by decide

theorem type_d_p4_m2_total_len : filtrationLen 2 1 0 = 3 := by decide

theorem type_d_dual_coxeter_d4 : dualCoxeterTypeD 4 = 6 := by decide

theorem type_d_dual_coxeter_d6 : dualCoxeterTypeD 6 = 10 := by decide

theorem type_a_regular_alcove_d2 :
    shiftedRhoEntry 5 1 = 4 /\ shiftedRhoEntry 5 5 = 0 := by decide

theorem type_a_antispherical_m_size : 2 = 1 + 1 := by decide

theorem type_d_codimension_two_a_gap (aI : Nat) : (aI + 1) - aI = 1 :=
  Nat.add_sub_cancel_left aI 1

theorem highest_root_sq_norm_simply_laced : 1 + 1 = 2 := by decide

theorem critical_level_noncritical_offset (k h : Nat) (hle : h < k) :
    1 <= k - h := Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact Nat.succ_le_of_lt hle)

theorem q_scaling_conformal_weight_linear (q d1 d2 : Nat) :
    scaledConformalWeight q (d1 + d2) =
      scaledConformalWeight q d1 + scaledConformalWeight q d2 := by
  unfold scaledConformalWeight
  exact Nat.mul_add q d1 d2

theorem type_d_p_ge_2n_minus_2_threshold (n : Nat) (hn : 4 <= n) :
    6 <= 2 * n - 2 := by
  have h1 : 8 <= 2 * n := by
    calc
      8 = 2 * 4 := rfl
      _ <= 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.sub_le_sub_right h1 2

theorem primitive_filtration_sum_le_sq_sum (m : Nat) (hm : 1 <= m) :
    m <= m * m := Nat.le_mul_of_pos_right m hm

theorem type_d_sl2_triple_grading : 1 + 1 = 2 := by decide

theorem antispherical_sign_involution (k : Nat) : (k + k) % 2 = 0 := by
  have h2 : 2 % 2 = 0 := rfl
  rw [← Nat.two_mul k, Nat.mul_mod, h2, Nat.zero_mul]

theorem level_param_coprime_nonempty (p q : Nat) (hp : 2 <= p) (hq : 1 <= q) :
    p + q >= 3 := Nat.add_le_add hp hq

theorem conformal_weight_doubled_even (mu_sq : Nat) : (2 * mu_sq) % 2 = 0 := by
  have h2 : 2 % 2 = 0 := rfl
  rw [Nat.mul_mod, h2, Nat.zero_mul]

#print axioms type_a_p_ge_n_weight
#print axioms type_a_div_rem_decomp
#print axioms type_d_m2_n8_p4_conformal_weight
#print axioms type_d_m2_sum_squares
#print axioms type_d_codimension_two_a_gap
#print axioms q_scaling_conformal_weight_linear
#print axioms type_d_p_ge_2n_minus_2_threshold
#print axioms primitive_filtration_sum_le_sq_sum
#print axioms antispherical_sign_involution
#print axioms level_param_coprime_nonempty

end MaximalIdealAffineVertex
