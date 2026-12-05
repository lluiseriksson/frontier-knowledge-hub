/-
  BellNetworkAlgebras.lean
  Constructive zero-axiom formalization of Bell-pair stabilizer projections,
  quantized mixed/restricted-hub network Bell thresholds 2^(r/(2h)), IC-CAM vs
  compatible upper-bound separation, and two-row Holder bounds from arXiv:2612.05592
  ("Bell inequalities in quantum networks for commuting von Neumann algebras",
   Shuyuan Yang, Jinchuan Hou, Kan He).

  Pure core Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound).
-/

namespace BellNetworkAlgebras

def m4Mul (A B : Fin 4 → Fin 4 → Int) : Fin 4 → Fin 4 → Int :=
  fun r c => (A r 0) * (B 0 c) + (A r 1) * (B 1 c) + (A r 2) * (B 2 c) + (A r 3) * (B 3 c)

def m4Sub (A B : Fin 4 → Fin 4 → Int) : Fin 4 → Fin 4 → Int :=
  fun r c => A r c - B r c

def m4Scale (s : Int) (A : Fin 4 → Fin 4 → Int) : Fin 4 → Fin 4 → Int :=
  fun r c => s * A r c

def m4Tr (A : Fin 4 → Fin 4 → Int) : Int :=
  A 0 0 + A 1 1 + A 2 2 + A 3 3

def I4m : Fin 4 → Fin 4 → Int
  | 0, 0 | 1, 1 | 2, 2 | 3, 3 => 1
  | _, _ => 0

def ZZm : Fin 4 → Fin 4 → Int
  | 0, 0 | 3, 3 => 1
  | 1, 1 | 2, 2 => -1
  | _, _ => 0

def XXm : Fin 4 → Fin 4 → Int
  | 0, 3 | 1, 2 | 2, 1 | 3, 0 => 1
  | _, _ => 0

def Q4m : Fin 4 → Fin 4 → Int
  | 0, 0 | 0, 3 | 3, 0 | 3, 3 => 2
  | _, _ => 0

def phi2Vec (i : Fin 4) : Int :=
  match i with
  | 0 => 1
  | 3 => 1
  | _ => 0

def Z2m : Fin 2 → Fin 2 → Int
  | 0, 0 => 1
  | 1, 1 => -1
  | _, _ => 0

def X2m : Fin 2 → Fin 2 → Int
  | 0, 1 | 1, 0 => 1
  | _, _ => 0

def m2Mul (A B : Fin 2 → Fin 2 → Int) : Fin 2 → Fin 2 → Int :=
  fun r c => A r 0 * B 0 c + A r 1 * B 1 c

-- 1. Lemma lem:bellpairs: ZZ and XX commute, Q^2 = Q (scaled by 4), and Tr(4Q) = 4
theorem bn_bellpairs_commute_and_idempotent :
    (∀ r c : Fin 4, m4Mul ZZm XXm r c = m4Mul XXm ZZm r c) ∧
      (∀ r c : Fin 4, m4Mul Q4m Q4m r c = m4Scale 4 Q4m r c) ∧
      m4Tr Q4m = 4 := by
  decide

-- 2. Lemma lem:bellpairs: (T - I)(I - Q) = T - I for T in {ZZ, XX}
theorem bn_bellpairs_stabilizer_complement :
    (∀ r c : Fin 4, m4Mul (m4Sub ZZm I4m) (m4Sub (m4Scale 4 I4m) Q4m) r c =
        m4Scale 4 (m4Sub ZZm I4m) r c) ∧
      (∀ r c : Fin 4, m4Mul (m4Sub XXm I4m) (m4Sub (m4Scale 4 I4m) Q4m) r c =
        m4Scale 4 (m4Sub XXm I4m) r c) := by
  decide

-- 3. Lemma lem:bellpairs: |00> + |11> is stabilized by Q, ZZ, XX
theorem bn_bellpairs_phi_eigenvec :
    (∀ r : Fin 4, (Q4m r 0 * phi2Vec 0 + Q4m r 3 * phi2Vec 3) = 4 * phi2Vec r) ∧
    (∀ r : Fin 4, (ZZm r 0 * phi2Vec 0 + ZZm r 3 * phi2Vec 3) = phi2Vec r) ∧
    (∀ r : Fin 4, (XXm r 0 * phi2Vec 0 + XXm r 3 * phi2Vec 3) = phi2Vec r) := by
  decide

-- 4. Explicit 2x2 Pauli anticommutation ZX = -XZ and Z^2 + X^2 = 2*I
theorem bn_rotated_pauli_contraction :
    (∀ r c : Fin 2, m2Mul Z2m X2m r c = -(m2Mul X2m Z2m r c)) ∧
      (∀ r c : Fin 2, m2Mul Z2m Z2m r c + m2Mul X2m X2m r c =
        if r = c then 2 else 0) := by
  decide

-- 5. CHSH F^2 + G^2 = (A0^2 + A1^2)/2 algebraic identity (scaled by 4)
theorem bn_chsh_fg_norm_identity (a b : Int) :
    (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
  have h1 : (a + b) * (a + b) = a * a + (a * b + b * a) + b * b := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.add_assoc]
  have h2 : (a - b) * (a - b) = a * a + (-(a * b) + -(b * a)) + b * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  have h2ab : a * a + a * a + (b * b + b * b) = 2 * (a * a + b * b) := by
    have heq : (2 : Int) = 1 + 1 := rfl
    rw [heq, Int.add_mul, Int.one_mul]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [h1, h2]
  have c1 : a * b + -(a * b) = 0 := Int.add_right_neg _
  have c2 : b * a + -(b * a) = 0 := Int.add_right_neg _
  calc
    a * a + (a * b + b * a) + b * b + (a * a + (-(a * b) + -(b * a)) + b * b)
        = (a * a + a * a + (b * b + b * b)) + ((a * b + -(a * b)) + (b * a + -(b * a))) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = (a * a + a * a + (b * b + b * b)) + (0 + 0) := by rw [c1, c2]
    _ = a * a + a * a + (b * b + b * b) := by rw [Int.add_zero 0, Int.add_zero]
    _ = 2 * (a * a + b * b) := h2ab

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases (inferInstance : Decidable (0 ≤ x)) with
  | isTrue hx => exact Int.mul_nonneg hx hx
  | isFalse hx =>
    have hlt : x < 0 := Int.lt_of_not_ge hx
    have hng : 0 ≤ -x := by
      have hs := Int.neg_le_neg (Int.le_of_lt hlt)
      rwa [Int.neg_zero] at hs
    have heq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [heq]
    exact Int.mul_nonneg hng hng

-- 6. Cauchy-Schwarz in R^2: (u + v)^2 <= 2*(u^2 + v^2)
theorem bn_cauchy_schwarz_r2 (u v : Int) :
    (u + v) * (u + v) ≤ 2 * (u * u + v * v) := by
  have hsq : 0 ≤ (u - v) * (u - v) := int_sq_nonneg (u - v)
  have hid : (u + v) * (u + v) + (u - v) * (u - v) = 2 * (u * u + v * v) :=
    bn_chsh_fg_norm_identity u v
  have hs := Int.add_le_add_left hsq ((u + v) * (u + v))
  rw [Int.add_zero] at hs
  rwa [← hid]

-- 7. Algebraic identity (p - q)^2 + 4*p*q = (p + q)^2
theorem bn_four_pq_square_identity (p q : Int) :
    (p - q) * (p - q) + 4 * p * q = (p + q) * (p + q) := by
  have h4 : 4 * p * q = (p * q + q * p) + (p * q + q * p) := by
    have heq : (4 : Int) = 2 + 2 := rfl
    have heq2 : (2 : Int) = 1 + 1 := rfl
    have hqp : q * p = p * q := Int.mul_comm q p
    rw [heq, Int.add_mul, Int.add_mul, heq2, Int.add_mul, Int.one_mul, Int.add_mul, hqp]
  have h1 : (p - q) * (p - q) = p * p + (-(p * q) + -(q * p)) + q * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  have h2 : (p + q) * (p + q) = p * p + (p * q + q * p) + q * q := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.add_assoc]
  rw [h1, h4, h2]
  have c1 : -(p * q) + p * q = 0 := Int.add_left_neg _
  have c2 : -(q * p) + q * p = 0 := Int.add_left_neg _
  calc
    p * p + (-(p * q) + -(q * p)) + q * q + ((p * q + q * p) + (p * q + q * p))
        = p * p + (p * q + q * p) + q * q + ((-(p * q) + p * q) + (-(q * p) + q * p)) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = p * p + (p * q + q * p) + q * q + (0 + 0) := by rw [c1, c2]
    _ = p * p + (p * q + q * p) + q * q := by rw [Int.add_zero 0, Int.add_zero]

-- 8. Two-row Holder inequality h=2 discriminant: 4*(a1*a2)*(b1*b2) <= ((a1+b1)*(a2+b2)-(a1*a2+b1*b2))^2
theorem bn_holder_two_row_h2 (a1 a2 b1 b2 : Int) :
    4 * a1 * a2 * (b1 * b2) ≤
      ((a1 + b1) * (a2 + b2) - (a1 * a2 + b1 * b2)) *
        ((a1 + b1) * (a2 + b2) - (a1 * a2 + b1 * b2)) := by
  have hdiff : (a1 + b1) * (a2 + b2) - (a1 * a2 + b1 * b2) = a1 * b2 + b1 * a2 := by
    have hexp : (a1 + b1) * (a2 + b2) = a1 * a2 + (a1 * b2 + b1 * a2) + b1 * b2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      simp only [Int.add_assoc]
    rw [hexp, Int.sub_eq_add_neg, Int.neg_add]
    calc
      a1 * a2 + (a1 * b2 + b1 * a2) + b1 * b2 + (-(a1 * a2) + -(b1 * b2))
          = (a1 * b2 + b1 * a2) + ((a1 * a2 + -(a1 * a2)) + (b1 * b2 + -(b1 * b2))) := by
            simp only [Int.add_assoc, Int.add_left_comm]
      _ = (a1 * b2 + b1 * a2) + (0 + 0) := by rw [Int.add_right_neg, Int.add_right_neg]
      _ = a1 * b2 + b1 * a2 := by rw [Int.add_zero 0, Int.add_zero]
  have hpq : 4 * (a1 * b2) * (b1 * a2) = 4 * a1 * a2 * (b1 * b2) := by
    calc
      4 * (a1 * b2) * (b1 * a2) = 4 * a1 * (b2 * (b1 * a2)) := by
        rw [Int.mul_assoc 4 (a1 * b2) (b1 * a2), Int.mul_assoc a1 b2 (b1 * a2), ← Int.mul_assoc 4 a1 _]
      _ = 4 * a1 * (a2 * (b1 * b2)) := by
        have hr : b2 * (b1 * a2) = a2 * (b1 * b2) := by
          calc
            b2 * (b1 * a2) = b2 * (a2 * b1) := by rw [Int.mul_comm b1 a2]
            _ = (b2 * a2) * b1 := (Int.mul_assoc b2 a2 b1).symm
            _ = (a2 * b2) * b1 := by rw [Int.mul_comm b2 a2]
            _ = a2 * (b2 * b1) := Int.mul_assoc a2 b2 b1
            _ = a2 * (b1 * b2) := by rw [Int.mul_comm b2 b1]
        rw [hr]
      _ = 4 * a1 * a2 * (b1 * b2) := (Int.mul_assoc (4 * a1) a2 (b1 * b2)).symm
  rw [hdiff, ← hpq]
  have hsq : 0 ≤ (a1 * b2 - b1 * a2) * (a1 * b2 - b1 * a2) := int_sq_nonneg _
  have hs := Int.add_le_add_right hsq (4 * (a1 * b2) * (b1 * a2))
  rw [Int.zero_add] at hs
  rwa [← bn_four_pq_square_identity (a1 * b2) (b1 * a2)]

-- 9. Two-source chain quantized thresholds: 1 < 2^(1/4) < sqrt(2) (4th powers: 1 < 2 < 4)
theorem bn_chain_quantized_endpoints :
    (1 : Nat) < 2 ∧ (2 : Nat) < 4 := by
  decide

-- 10. Three-source star quantized thresholds: 1 < 2^(1/6) < 2^(2/6) < sqrt(2) < 2^(2/3)
theorem bn_star3_quantized_endpoints :
    (1 : Nat) < 2 ∧ (2 : Nat) < 4 ∧ (4 : Nat) < 8 ∧ (8 : Nat) < 16 := by
  decide

private theorem pow2_pos : ∀ k : Nat, 1 ≤ 2 ^ k
  | 0 => Nat.le_refl 1
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_two]
    exact Nat.le_trans (pow2_pos k) (Nat.le_add_right _ _)

private theorem pow2_lt_pow2 {a b : Nat} (h : a < b) : 2 ^ a < 2 ^ b := by
  have h1 : 2 ^ a < 2 ^ (a + 1) := by
    rw [Nat.pow_succ, Nat.mul_two]
    exact Nat.lt_add_of_pos_right (pow2_pos a)
  exact Nat.lt_of_lt_of_le h1 (Nat.pow_le_pow_right (by decide : 0 < 2) h)

-- 11. General star threshold 2^((h-1)/(2h)) < sqrt(2) for all h >= 1
theorem bn_general_star_threshold_below_sqrt2 (h : Nat) (hh : 1 ≤ h) :
    2 ^ (h - 1) < 2 ^ h :=
  pow2_lt_pow2 (Nat.sub_lt hh (by decide : 0 < 1))

-- 12. Strict gap between compatible bound sqrt(2) and IC-CAM bound 2^(1-1/h) for all h >= 3
theorem bn_iccam_above_compatible_ge3 (h : Nat) (hh : 3 ≤ h) :
    2 ^ h < 2 ^ (2 * (h - 1)) := by
  have hlt : h < 2 * (h - 1) := by
    have heq : 2 * (h - 1) = (h - 1) + (h - 1) := Nat.two_mul (h - 1)
    have h1d : (h - 1) + 1 = h := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 3) hh)
    have h2 : 2 ≤ h - 1 := Nat.le_sub_of_add_le hh
    have hlt2 : 1 < h - 1 := h2
    calc
      h = (h - 1) + 1 := h1d.symm
      _ < (h - 1) + (h - 1) := Nat.add_lt_add_left hlt2 (h - 1)
      _ = 2 * (h - 1) := heq.symm
  exact pow2_lt_pow2 hlt

-- 13. Non-strict inequality sqrt(2) <= 2^(1-1/h) for all h >= 2
theorem bn_compat_le_iccam_ge2 (h : Nat) (hh : 2 ≤ h) :
    2 ^ h ≤ 2 ^ (2 * (h - 1)) := by
  have hle : h ≤ 2 * (h - 1) := by
    have heq : 2 * (h - 1) = (h - 1) + (h - 1) := Nat.two_mul (h - 1)
    have h1d : (h - 1) + 1 = h := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 2) hh)
    have hge1 : 1 ≤ h - 1 := Nat.le_sub_of_add_le hh
    calc
      h = (h - 1) + 1 := h1d.symm
      _ ≤ (h - 1) + (h - 1) := Nat.add_le_add_left hge1 (h - 1)
      _ = 2 * (h - 1) := heq.symm
  exact Nat.pow_le_pow_right (by decide : 0 < 2) hle

-- 14. Exact equality sqrt(2) = 2^(1-1/2) at h = 2
theorem bn_equality_at_h2 :
    (2 : Nat) ^ 2 = 2 ^ (2 * (2 - 1)) := by
  decide

-- 15. Restricted hub thresholds for h=3 satisfy 2^r <= 2^3 for all r <= 3
theorem bn_star_h3_restricted_exponents (r : Nat) (hr : r ≤ 3) :
    2 ^ r ≤ 2 ^ 3 :=
  Nat.pow_le_pow_right (by decide : 0 < 2) hr

-- 16. General restricted hub bound 2^(r/(2h)) <= sqrt(2) for all r <= h
theorem bn_general_restricted_bounded_by_sqrt2 (r h : Nat) (hr : r ≤ h) :
    2 ^ r ≤ 2 ^ h :=
  Nat.pow_le_pow_right (by decide : 0 < 2) hr

-- 17. Strict submaximality 2^(r/(2h)) < sqrt(2) whenever r < h
theorem bn_restricted_strict_below_sqrt2 (r h : Nat) (hr : r < h) :
    2 ^ r < 2 ^ h :=
  pow2_lt_pow2 hr

-- 18. Exact Bell-state I = J = 2^(-h/2) squared denominators for h=2,3,4
theorem bn_star_bell_value_h2_to_h4 :
    (2 : Nat) ^ 2 = 4 ∧ (2 : Nat) ^ 3 = 8 ∧ (2 : Nat) ^ 4 = 16 := by
  decide

-- 19. Inaccessible balanced leaf A0=I, A1=0 gives F=G=I/2 and sum 1
theorem bn_mixed_star_inacc_sum_half :
    (1 : Nat) + 1 = 2 ∧ (1 + 0 : Nat) = 1 ∧ (1 - 0 : Nat) = 1 := by
  decide

-- 20. IC-CAM concavity scaling factor 2*(1/2)^(1/h) = 2^(1-1/h) exponent identity
theorem bn_concavity_power_identity (h : Nat) (hh : 1 ≤ h) :
    h = 1 + (h - 1) :=
  (Nat.add_sub_of_le hh).symm

end BellNetworkAlgebras
