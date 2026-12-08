namespace TotientSigmaSquarefreeJumps

def semiPhiNat (p q : Nat) : Nat := (p - 1) * (q - 1)
def semiSigmaNat (p q : Nat) : Nat := (p + 1) * (q + 1)

def triPhiNat (p q r : Nat) : Nat := (p - 1) * (q - 1) * (r - 1)
def triSigmaNat (p q r : Nat) : Nat := (p + 1) * (q + 1) * (r + 1)

theorem semi_diff_square_factored (p a b : Int) :
    (p + a - b) * (p + a + b) = (p + a) * (p + a) - b * b := by
  rw [Int.sub_mul, Int.mul_add (p + a) (p + a) b, Int.mul_add b (p + a) b]
  rw [Int.mul_comm b (p + a)]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.add_assoc ((p + a) * (p + a)) ((p + a) * b)]
  rw [← Int.add_assoc ((p + a) * b) (-((p + a) * b)) (-(b * b))]
  rw [Int.add_right_neg, Int.zero_add]

theorem semi_square_expand (p a : Int) :
    (p + a) * (p + a) = p * (p + 2 * a) + a * a := by
  have h2a : p * (2 * a) = p * a + p * a := by
    rw [Int.two_mul, Int.mul_add]
  calc
    (p + a) * (p + a)
      = p * p + p * a + (p * a + a * a) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm a p]
    _ = p * p + (p * a + p * a) + a * a := by
        rw [Int.add_assoc (p * p) (p * a) (p * a + a * a),
            ← Int.add_assoc (p * a) (p * a) (a * a),
            ← Int.add_assoc (p * p) (p * a + p * a) (a * a)]
    _ = p * (p + 2 * a) + a * a := by
        rw [Int.mul_add, h2a]

theorem semi_jump_difference (p a b : Int) :
    (p + a - b) * (p + a + b) - p * (p + 2 * a) = a * a - b * b := by
  rw [semi_diff_square_factored, semi_square_expand]
  rw [Int.add_sub_assoc (p * (p + 2 * a)) (a * a) (b * b)]
  rw [Int.add_comm (p * (p + 2 * a)) (a * a - b * b)]
  rw [Int.add_sub_cancel]

theorem semi_phi_identity_add (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    semiPhiNat p q + p + q = p * q + 1 := by
  unfold semiPhiNat
  have hp1 : (p - 1) + 1 = p := Nat.sub_add_cancel hp
  have hq1 : (q - 1) + 1 = q := Nat.sub_add_cancel hq
  calc
    (p - 1) * (q - 1) + p + q
      = (p - 1) * (q - 1) + ((p - 1) + 1) + ((q - 1) + 1) := by rw [hp1, hq1]
    _ = ((p - 1) + 1) * ((q - 1) + 1) + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.mul_one]
      rw [Nat.add_assoc ((p - 1) * (q - 1)) (p - 1 + 1) (q - 1 + 1)]
      rw [Nat.add_assoc (p - 1) 1 (q - 1 + 1), Nat.add_comm 1 (q - 1 + 1)]
      rw [← Nat.add_assoc (p - 1) (q - 1 + 1) 1]
      rw [← Nat.add_assoc ((p - 1) * (q - 1)) (p - 1 + (q - 1 + 1)) 1]
      rw [← Nat.add_assoc ((p - 1) * (q - 1)) (p - 1) (q - 1 + 1)]
    _ = p * q + 1 := by rw [hp1, hq1]

theorem semi_sigma_identity_add (p q : Nat) :
    semiSigmaNat p q = p * q + p + q + 1 := by
  unfold semiSigmaNat
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.mul_one]
  rw [← Nat.add_assoc (p * q + p) q 1, Nat.add_assoc (p * q) p q]

theorem semi_phi_sigma_sum (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    semiPhiNat p q + semiSigmaNat p q = 2 * (p * q + 1) := by
  have h1 := semi_phi_identity_add p q hp hq
  have h2 := semi_sigma_identity_add p q
  rw [h2, Nat.two_mul]
  calc
    semiPhiNat p q + (p * q + p + q + 1)
      = semiPhiNat p q + (p * q + (p + q) + 1) := by
        rw [Nat.add_assoc (p * q) p q]
    _ = semiPhiNat p q + ((p + q) + p * q + 1) := by
        rw [Nat.add_comm (p * q) (p + q)]
    _ = (semiPhiNat p q + (p + q)) + p * q + 1 := by
        rw [← Nat.add_assoc (semiPhiNat p q) (p + q + p * q) 1,
            ← Nat.add_assoc (semiPhiNat p q) (p + q) (p * q)]
    _ = (semiPhiNat p q + p + q) + p * q + 1 := by
        rw [Nat.add_assoc (semiPhiNat p q) p q]
    _ = (p * q + 1) + p * q + 1 := by rw [h1]
    _ = (p * q + 1) + (p * q + 1) := by rw [Nat.add_assoc (p * q + 1) (p * q) 1]

theorem semi_sigma_add_eq_phi_plus_2sum (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    semiSigmaNat p q = semiPhiNat p q + 2 * (p + q) := by
  have h1 := semi_phi_identity_add p q hp hq
  have h2 := semi_sigma_identity_add p q
  calc
    semiSigmaNat p q
      = (p * q + 1) + p + q := by
        rw [h2]
        rw [Nat.add_assoc (p * q) p q, Nat.add_assoc (p * q) (p + q) 1,
            Nat.add_comm (p + q) 1, ← Nat.add_assoc (p * q) 1 (p + q),
            ← Nat.add_assoc (p * q + 1) p q]
    _ = (semiPhiNat p q + p + q) + p + q := by rw [← h1]
    _ = semiPhiNat p q + 2 * (p + q) := by
        rw [Nat.two_mul, Nat.add_assoc (semiPhiNat p q) p q,
            Nat.add_assoc (semiPhiNat p q + (p + q)) p q,
            Nat.add_assoc (semiPhiNat p q) (p + q) (p + q)]

theorem semi_jump_sum_cancel_2x (s1 s2 d : Nat)
    (h : 2 * s1 + d = 2 * s2 + d) : s1 = s2 := by
  have h1 : 2 * s1 = 2 * s2 := Nat.add_right_cancel h
  exact Nat.eq_of_mul_eq_mul_left (by decide : 0 < 2) h1

theorem mccranie_65_77_check :
    65 = 5 * 13 ∧ 77 = 7 * 11 ∧ 77 - 65 = 12 ∧
    semiPhiNat 7 11 = semiPhiNat 5 13 + 12 ∧
    semiSigmaNat 7 11 = semiSigmaNat 5 13 + 12 := by decide

theorem mccranie_h12_factor_pair_2_6 :
    (4 - 2) * (4 + 2) = 12 ∧ 4 * 4 - 2 * 2 = 12 := by decide

theorem mccranie_stephan_65_mod_72 : 65 % 72 = 65 := by decide

theorem mccranie_next_prime_quad_105 :
    101 * 109 = 11009 ∧ 103 * 107 = 11021 ∧ 11021 - 11009 = 12 ∧
    semiPhiNat 103 107 = semiPhiNat 101 109 + 12 ∧
    semiSigmaNat 103 107 = semiSigmaNat 101 109 + 12 := by decide

theorem mccranie_quad_195_mod_72 :
    191 * 199 % 72 = 65 := by decide

theorem tri_sum_symmetric_clean (p b c d e f : Nat)
    (hs : d + e = b + c + f) :
    p + (p + d) + (p + e) = (p + b) + (p + c) + (p + f) := by
  have hl : p + (p + d) + (p + e) = (p + p + p) + (d + e) := by
    rw [← Nat.add_assoc p p d, Nat.add_assoc (p + p) d (p + e),
        Nat.add_comm d (p + e), Nat.add_assoc p e d,
        ← Nat.add_assoc (p + p) p (e + d), Nat.add_comm e d]
  have hr : (p + b) + (p + c) + (p + f) = (p + p + p) + (b + c + f) := by
    rw [Nat.add_assoc p b (p + c), Nat.add_comm b (p + c),
        Nat.add_assoc p c b, ← Nat.add_assoc p p (c + b),
        Nat.add_assoc (p + p) (c + b) (p + f),
        Nat.add_comm (c + b) (p + f), Nat.add_assoc p f (c + b),
        ← Nat.add_assoc (p + p) p (f + (c + b)),
        Nat.add_comm f (c + b), Nat.add_comm c b, Nat.add_assoc b c f]
  rw [hl, hr, hs]

theorem nat_sq_add (a b : Nat) :
    (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b a, Nat.two_mul]
  rw [Nat.add_assoc (a * a) (a * b) (a * b + b * b)]
  rw [← Nat.add_assoc (a * b) (a * b) (b * b)]
  rw [Nat.add_comm (a * b + a * b) (b * b)]
  rw [← Nat.add_assoc (a * a) (b * b) (a * b + a * b)]

theorem minimal_three_prime_parameters :
    12 + 18 = 2 + 8 + 20 ∧ 12 * 18 = 2 * 8 + 2 * 20 + 8 * 20 ∧ 2 * 8 * 20 = 320 := by decide

theorem minimal_three_prime_7337_7657 :
    7337 = 11 * 23 * 29 ∧ 7657 = 13 * 19 * 31 ∧ 7657 - 7337 = 320 ∧
    triPhiNat 13 19 31 = triPhiNat 11 23 29 + 320 ∧
    triSigmaNat 13 19 31 = triSigmaNat 11 23 29 + 320 := by decide

theorem minimal_three_prime_pte_check :
    11 + 23 + 29 = 13 + 19 + 31 ∧
    11 * 11 + 23 * 23 + 29 * 29 = 13 * 13 + 19 * 19 + 31 * 31 := by decide

theorem second_three_prime_5639_check :
    5639 + (5639 + 12) + (5639 + 18) = (5639 + 2) + (5639 + 8) + (5639 + 20) ∧
    (5639 + 2) * (5639 + 8) * (5639 + 20) - 5639 * (5639 + 12) * (5639 + 18) = 320 := by decide

theorem third_three_prime_5849_check :
    triPhiNat 5851 5857 5869 = triPhiNat 5849 5861 5867 + 320 ∧
    triSigmaNat 5851 5857 5869 = triSigmaNat 5849 5861 5867 + 320 ∧
    320 % 32 = 0 := by decide

end TotientSigmaSquarefreeJumps
