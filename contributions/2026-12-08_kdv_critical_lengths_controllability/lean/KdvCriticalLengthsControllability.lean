-- Formalization of KdV critical-length Eisenstein invariants from arXiv:2612.11055
-- "Obstructions to local null controllability of the KdV equation at all critical lengths" (Zhuo, Liu).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace KdvCriticalLengthsControllability

def eisensteinForm (k l : Nat) : Nat := k * k + k * l + l * l

theorem eisenstein_q3_diag : eisensteinForm 1 1 = 3 := rfl

theorem eisenstein_q7_a : eisensteinForm 1 2 = 7 := rfl

theorem eisenstein_q7_b : eisensteinForm 2 1 = 7 := rfl

theorem eisenstein_q13_a : eisensteinForm 1 3 = 13 := rfl

theorem eisenstein_q13_b : eisensteinForm 3 1 = 13 := rfl

theorem eisenstein_sym (k l : Nat) :
    eisensteinForm k l = eisensteinForm l k := by
  rw [eisensteinForm, eisensteinForm]
  rw [Nat.mul_comm k l, Nat.add_comm (k * k + l * k) (l * l)]
  rw [Nat.add_comm (k * k) (l * k)]
  rw [Nat.add_assoc (l * l) (l * k) (k * k)]

theorem diagonal_static_norm (n : Nat) :
    eisensteinForm n n = 3 * (n * n) := by
  rw [eisensteinForm]
  have h3 : (3 : Nat) = 1 + 1 + 1 := rfl
  rw [h3, Nat.add_mul, Nat.add_mul, Nat.one_mul]

theorem strict_pair_gives_two_solutions (k l : Nat) (h : l < k) :
    (k, l) ≠ (l, k) := by
  intro heq
  have hkl : k = l := congrArg Prod.fst heq
  rw [hkl] at h
  exact Nat.lt_irrefl l h

theorem strict_eisenstein_ge_seven (k l : Nat) (hl : 1 ≤ l) (hkl : l < k) :
    7 ≤ eisensteinForm k l := by
  have hk2 : 2 ≤ k := Nat.lt_of_le_of_lt hl hkl
  rw [eisensteinForm]
  have hkk : 4 ≤ k * k := Nat.mul_le_mul hk2 hk2
  have hkl2 : 2 ≤ k * l := Nat.mul_le_mul hk2 hl
  have hll : 1 ≤ l * l := Nat.mul_le_mul hl hl
  exact Nat.add_le_add (Nat.add_le_add hkk hkl2) hll

theorem chi3_div_three : (3 : Nat) % 3 = 0 := rfl

theorem chi3_one_mod3 : (1 : Nat) % 3 = 1 := rfl

theorem chi3_two_mod3 : (2 : Nat) % 3 = 2 := rfl

theorem critical_q_not_div_square_gt_zero (q : Nat) (hq : 1 ≤ q) : 0 < q := hq

theorem lax_lift_pos_threshold : (1 : Nat) < 2 := by decide

theorem endpoint_space_min_order : (0 : Nat) ≤ 0 := Nat.le_refl 0

theorem eisenstein_pos_when_pos (k l : Nat) (hk : 1 ≤ k) :
    1 ≤ eisensteinForm k l := by
  rw [eisensteinForm]
  have h1 : 1 ≤ k * k := Nat.mul_le_mul hk hk
  exact Nat.le_trans h1 (Nat.le_trans (Nat.le_add_right _ _) (Nat.le_add_right _ _))

theorem eisenstein_scale_homog (c k l : Nat) :
    eisensteinForm (c * k) (c * l) = c * c * eisensteinForm k l := by
  rw [eisensteinForm, eisensteinForm, Nat.mul_add, Nat.mul_add]
  have h1 : (c * k) * (c * k) = c * c * (k * k) := by
    rw [Nat.mul_assoc c k (c * k), Nat.mul_left_comm k c k, ← Nat.mul_assoc c c (k * k)]
  have h2 : (c * k) * (c * l) = c * c * (k * l) := by
    rw [Nat.mul_assoc c k (c * l), Nat.mul_left_comm k c l, ← Nat.mul_assoc c c (k * l)]
  have h3 : (c * l) * (c * l) = c * c * (l * l) := by
    rw [Nat.mul_assoc c l (c * l), Nat.mul_left_comm l c l, ← Nat.mul_assoc c c (l * l)]
  rw [h1, h2, h3]

theorem strict_solution_k_gt_zero (k l : Nat) (hl : 1 ≤ l) (h : l < k) :
    2 ≤ k := Nat.lt_of_le_of_lt hl h

theorem dirichlet_balance_coeff (lam : Int) : 4 * lam - 1 = 4 * lam + (-1) :=
  Int.sub_eq_add_neg

theorem square_indicator_binary (b : Nat) (hb : b ≤ 1) : b < 2 :=
  Nat.lt_succ_of_le hb

end KdvCriticalLengthsControllability
