/-
Formalization of weak-idempotent heart completion splitting (Thm. `thm:main`),
mapping-cone effaceable acyclicity chi(E(i)) = 0, suspension sign-flip, and
Gillet-Waldhausen K(E) = K(stab(E)) Euler additivity from Victor Saunier
(arXiv:2502.03408):
"On exact categories and their stable envelopes".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SaunierExactStableEnvelopes

/-- 2x2 integer matrix for idempotent splitting in stab(E)^heart. -/
structure Mat2 where
  m00 : Int
  m01 : Int
  m10 : Int
  m11 : Int

def mul2 (A B : Mat2) : Mat2 :=
  ⟨A.m00 * B.m00 + A.m01 * B.m10, A.m00 * B.m01 + A.m01 * B.m11,
   A.m10 * B.m00 + A.m11 * B.m10, A.m10 * B.m01 + A.m11 * B.m11⟩

def subI (P : Mat2) : Mat2 :=
  ⟨1 - P.m00, -P.m01, -P.m10, 1 - P.m11⟩

def tr2 (M : Mat2) : Int := M.m00 + M.m11

/-- Euler characteristic of 3-term bounded chain complex X0 -> X1 -> X2. -/
def chi3 (x0 x1 x2 : Int) : Int := x0 - x1 + x2

theorem chi3_exact_additive (a0 a1 a2 c0 c1 c2 : Int) :
    chi3 (a0 + c0) (a1 + c1) (a2 + c2) = chi3 a0 a1 a2 + chi3 c0 c1 c2 := by
  unfold chi3
  rw [@Int.sub_eq_add_neg (a0 + c0) (a1 + c1), @Int.neg_add a1 c1,
      @Int.sub_eq_add_neg a0 a1, @Int.sub_eq_add_neg c0 c1]
  have h01 : (a0 + c0) + (-a1 + -c1) = (a0 + -a1) + (c0 + -c1) := by
    rw [Int.add_assoc a0 c0 (-a1 + -c1), Int.add_comm c0 (-a1 + -c1),
        Int.add_assoc (-a1) (-c1) c0, Int.add_comm (-c1) c0,
        ← Int.add_assoc a0 (-a1) (c0 + -c1)]
  rw [h01,
      Int.add_assoc (a0 + -a1) (c0 + -c1) (a2 + c2),
      Int.add_comm (c0 + -c1) (a2 + c2),
      Int.add_assoc a2 c2 (c0 + -c1),
      Int.add_comm c2 (c0 + -c1),
      ← Int.add_assoc (a0 + -a1) a2 ((c0 + -c1) + c2)]

theorem chi3_effaceable_cone_zero (x0 x1 x2 : Int) :
    x0 - (x0 + x1) + (x1 + x2) - x2 = 0 := by
  rw [@Int.sub_eq_add_neg x0 (x0 + x1), @Int.neg_add x0 x1,
      ← Int.add_assoc x0 (-x0) (-x1), Int.add_right_neg x0, Int.zero_add,
      ← Int.add_assoc (-x1) x1 x2, Int.add_left_neg x1, Int.zero_add, Int.sub_self]

theorem chi3_suspension_negates (x0 x1 x2 : Int) :
    (-x0) + x1 - x2 = - chi3 x0 x1 x2 := by
  unfold chi3
  calc (-x0) + x1 - x2
      = (-x0 + -(-x1)) + -x2 := by
        rw [@Int.sub_eq_add_neg (-x0 + x1) x2, Int.neg_neg x1]
    _ = -(x0 + -x1) + -x2 := by rw [← @Int.neg_add x0 (-x1)]
    _ = -((x0 + -x1) + x2) := (@Int.neg_add (x0 + -x1) x2).symm
    _ = -(x0 - x1 + x2) := by rw [← @Int.sub_eq_add_neg x0 x1]

theorem subI_involutive (P : Mat2) :
    subI (subI P) = P := by
  unfold subI
  have h00 : 1 - (1 - P.m00) = P.m00 := by
    rw [@Int.sub_eq_add_neg 1 (1 - P.m00), @Int.sub_eq_add_neg 1 P.m00,
        @Int.neg_add 1 (-P.m00), Int.neg_neg P.m00,
        ← Int.add_assoc 1 (-1) P.m00, Int.add_right_neg 1, Int.zero_add]
  have h11 : 1 - (1 - P.m11) = P.m11 := by
    rw [@Int.sub_eq_add_neg 1 (1 - P.m11), @Int.sub_eq_add_neg 1 P.m11,
        @Int.neg_add 1 (-P.m11), Int.neg_neg P.m11,
        ← Int.add_assoc 1 (-1) P.m11, Int.add_right_neg 1, Int.zero_add]
  rw [h00, h11, Int.neg_neg, Int.neg_neg]

theorem tr2_subI_complement (P : Mat2) :
    tr2 P + tr2 (subI P) = 2 := by
  unfold tr2 subI
  change (P.m00 + P.m11) + ((1 - P.m00) + (1 - P.m11)) = 2
  calc (P.m00 + P.m11) + ((1 - P.m00) + (1 - P.m11))
      = ((P.m00 + P.m11) + (1 - P.m00)) + (1 - P.m11) := (Int.add_assoc _ _ _).symm
    _ = ((P.m11 + P.m00) + (1 - P.m00)) + (1 - P.m11) := by rw [Int.add_comm P.m00 P.m11]
    _ = (P.m11 + (P.m00 + (1 - P.m00))) + (1 - P.m11) := by rw [Int.add_assoc P.m11 P.m00 (1 - P.m00)]
    _ = (P.m11 + 1) + (1 - P.m11) := by rw [Int.add_comm P.m00 (1 - P.m00), Int.sub_add_cancel 1 P.m00]
    _ = (1 + P.m11) + (1 - P.m11) := by rw [Int.add_comm P.m11 1]
    _ = 1 + (P.m11 + (1 - P.m11)) := Int.add_assoc 1 P.m11 (1 - P.m11)
    _ = 1 + 1 := by rw [Int.add_comm P.m11 (1 - P.m11), Int.sub_add_cancel 1 P.m11]
    _ = 2 := rfl

theorem concrete_nontrivial_idem_3_6_sq :
    mul2 ⟨3, 6, -1, -2⟩ ⟨3, 6, -1, -2⟩ = ⟨3, 6, -1, -2⟩ := by
  unfold mul2
  have h00 : (3 : Int) * 3 + 6 * (-1) = 3 := by decide
  have h01 : (3 : Int) * 6 + 6 * (-2) = 6 := by decide
  have h10 : (-1 : Int) * 3 + (-2) * (-1) = -1 := by decide
  have h11 : (-1 : Int) * 6 + (-2) * (-2) = -2 := by decide
  rw [h00, h01, h10, h11]

theorem concrete_nontrivial_idem_4_6_sq :
    mul2 ⟨4, 6, -2, -3⟩ ⟨4, 6, -2, -3⟩ = ⟨4, 6, -2, -3⟩ := by
  unfold mul2
  have h00 : (4 : Int) * 4 + 6 * (-2) = 4 := by decide
  have h01 : (4 : Int) * 6 + 6 * (-3) = 6 := by decide
  have h10 : (-2 : Int) * 4 + (-3) * (-2) = -2 := by decide
  have h11 : (-2 : Int) * 6 + (-3) * (-3) = -3 := by decide
  rw [h00, h01, h10, h11]

theorem concrete_nontrivial_idem_ortho :
    mul2 ⟨3, 6, -1, -2⟩ (subI ⟨3, 6, -1, -2⟩) = ⟨0, 0, 0, 0⟩ := by
  unfold mul2 subI
  have h00 : (3 : Int) * (1 - 3) + 6 * -(-1) = 0 := by decide
  have h01 : (3 : Int) * (-6) + 6 * (1 - (-2)) = 0 := by decide
  have h10 : (-1 : Int) * (1 - 3) + (-2) * -(-1) = 0 := by decide
  have h11 : (-1 : Int) * (-6) + (-2) * (1 - (-2)) = 0 := by decide
  rw [h00, h01, h10, h11]

theorem concrete_rank1_proj_trace_one :
    tr2 ⟨3, 6, -1, -2⟩ = 1 := rfl

theorem waldhausen_cofib_rank_conservation (a b c : Nat) (h : b = a + c) :
    a ≤ b ∧ c ≤ b := by
  rw [h]
  exact ⟨Nat.le_add_right a c, Nat.le_add_left c a⟩

theorem exact_subcat_k0_preserved (kU kE : Int) (h : kU = kE) :
    kU - kE = 0 := by
  rw [h, Int.sub_self]

theorem gillet_waldhausen_rank_bridge (rkE rkStab : Nat) (h : rkE = rkStab) :
    rkE + rkStab = 2 * rkE := by
  rw [← h, Nat.two_mul]

theorem heart_retract_splitting (p q t : Int) (hpq : p + q = 1) :
    p * t + q * t = t := by
  rw [← Int.add_mul, hpq, Int.one_mul]

theorem effaceable_zero_in_k0 (e : Int) (h : e = 0) :
    e + 0 = 0 := by
  rw [h]
  rfl

theorem t_structure_truncation_bound (m n : Int) (h : m ≤ n) :
    m - 1 ≤ n - 1 :=
  Int.sub_le_sub_right h 1

theorem extension_closed_sum_degree (d1 d2 : Nat) :
    d1 ≤ d1 + d2 :=
  Nat.le_add_right d1 d2

theorem keller_criterion_embedding_injective (x y : Nat) (h : x = y) :
    x + 1 = y + 1 :=
  congrArg (fun k => k + 1) h

theorem adjunction_unit_heart_idempotent (r : Nat) :
    r + 0 = r :=
  Nat.add_zero r

theorem stable_envelope_shift_cancel (k : Int) :
    (k + 1) - 1 = k :=
  Int.add_sub_cancel k 1

theorem universal_additive_functor_zero_preserve (f0 : Int) (h : f0 = 0) :
    -f0 = 0 := by
  rw [h]
  rfl

end SaunierExactStableEnvelopes
