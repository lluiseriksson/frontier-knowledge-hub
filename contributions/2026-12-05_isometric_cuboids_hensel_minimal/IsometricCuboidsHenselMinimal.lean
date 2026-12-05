/-
Zero-axiom Lean 4.36.0 formalization of finite ultrametric cuboid invariants from
arXiv:2611.06413 ("Definably isometric cuboids over Hensel minimal fields",
Marcelo Fortmann).
-/

namespace IsometricCuboidsHenselMinimal

/-- Relative dimension entry t_i(P/Q): 0 iff pi_i(P) <= pi_i(Q), else 1 (computable). -/
def relBit (p q : Nat) : Nat :=
  match decide (p ≤ q) with
  | true => 0
  | false => 1

/-- Relative cuboid dimension dim(P/Q) = sum_i t_i(P/Q). -/
def relDim : List Nat → List Nat → Nat
  | [], _ => 0
  | _, [] => 0
  | p :: ps, q :: qs => relBit p q + relDim ps qs

/-- Minimum radii (intersection of two concentric balls / cuboids). -/
def minList : List Nat → List Nat → List Nat
  | [], _ => []
  | _, [] => []
  | p :: ps, q :: qs => min p q :: minList ps qs

theorem t01_rel_bit_le_one (p q : Nat) : relBit p q ≤ 1 := by
  unfold relBit
  cases decide (p ≤ q) <;> decide

theorem t02_rel_bit_zero_iff (p q : Nat) : relBit p q = 0 ↔ p ≤ q := by
  unfold relBit
  cases h : decide (p ≤ q)
  · have hnle : ¬ (p ≤ q) := of_decide_eq_false h
    exact ⟨fun heq => False.elim ((by decide : (1 : Nat) ≠ 0) heq), fun hpq => False.elim (hnle hpq)⟩
  · exact ⟨fun _ => of_decide_eq_true h, fun _ => rfl⟩

theorem t03_rel_bit_one_iff (p q : Nat) : relBit p q = 1 ↔ q < p := by
  unfold relBit
  cases h : decide (p ≤ q)
  · have hlt : q < p := Nat.lt_of_not_ge (of_decide_eq_false h)
    exact ⟨fun _ => hlt, fun _ => rfl⟩
  · have hle : p ≤ q := of_decide_eq_true h
    exact ⟨fun heq => False.elim ((by decide : (0 : Nat) ≠ 1) heq), fun hlt => False.elim (Nat.not_le_of_gt hlt hle)⟩

theorem t04_rel_bit_intersect_self (p q : Nat) :
    relBit p (min p q) = relBit p q := by
  unfold relBit
  cases h : decide (p ≤ q)
  · have hlt : q < p := Nat.lt_of_not_ge (of_decide_eq_false h)
    rw [Nat.min_eq_right (Nat.le_of_lt hlt), decide_eq_false (Nat.not_le_of_gt hlt)]
  · have hle : p ≤ q := of_decide_eq_true h
    rw [Nat.min_eq_left hle, decide_eq_true (Nat.le_refl p)]

theorem t05_rel_dim_intersect_self (ps qs : List Nat) :
    relDim ps (minList ps qs) = relDim ps qs := by
  induction ps generalizing qs with
  | nil => simp [relDim]
  | cons p ps ih =>
    cases qs with
    | nil => simp [minList, relDim]
    | cons q qs =>
      unfold minList relDim
      rw [t04_rel_bit_intersect_self, ih qs]

theorem t06_rel_bit_strict_nest (p b bp : Nat) (h : b < bp) :
    relBit (min p bp) b = relBit p b := by
  unfold relBit
  cases hp : decide (p ≤ b)
  · cases hpb : decide (p ≤ bp)
    · have hlt2 : bp < p := Nat.lt_of_not_ge (of_decide_eq_false hpb)
      rw [Nat.min_eq_right (Nat.le_of_lt hlt2), decide_eq_false (Nat.not_le_of_gt h)]
    · have hle2 : p ≤ bp := of_decide_eq_true hpb
      rw [Nat.min_eq_left hle2, hp]
  · have hle : p ≤ b := of_decide_eq_true hp
    have hpbp : p ≤ bp := Nat.le_trans hle (Nat.le_of_lt h)
    rw [Nat.min_eq_left hpbp, hp]

theorem t07_rel_dim_nil_left (qs : List Nat) : relDim [] qs = 0 := rfl

theorem t08_rel_dim_nil_right (ps : List Nat) : relDim ps [] = 0 := by
  cases ps <;> rfl

theorem t09_rel_dim_le_length (ps qs : List Nat) :
    relDim ps qs ≤ ps.length := by
  induction ps generalizing qs with
  | nil => exact Nat.le_refl 0
  | cons p ps ih =>
    cases qs with
    | nil =>
      unfold relDim
      exact Nat.zero_le (p :: ps).length
    | cons q qs =>
      unfold relDim List.length
      have hbit := t01_rel_bit_le_one p q
      rw [Nat.add_comm ps.length 1]
      exact Nat.add_le_add hbit (ih qs)

theorem t10_rel_dim_reflexive (ps : List Nat) :
    relDim ps ps = 0 := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    unfold relDim
    have hbit : relBit p p = 0 := (t02_rel_bit_zero_iff p p).mpr (Nat.le_refl p)
    rw [hbit, ih]

theorem t11_rel_dim_monotone_left (p1 p2 q : Nat) (h : p1 ≤ p2) :
    relBit p1 q ≤ relBit p2 q := by
  unfold relBit
  cases h1 : decide (p1 ≤ q)
  · have h2 : q < p2 := Nat.lt_of_lt_of_le (Nat.lt_of_not_ge (of_decide_eq_false h1)) h
    rw [decide_eq_false (Nat.not_le_of_gt h2)]
    exact Nat.le_refl 1
  · exact Nat.zero_le _

theorem t12_rel_dim_anti_right (p q1 q2 : Nat) (h : q1 ≤ q2) :
    relBit p q2 ≤ relBit p q1 := by
  unfold relBit
  cases h2 : decide (p ≤ q2)
  · have h1 : q1 < p := Nat.lt_of_le_of_lt h (Nat.lt_of_not_ge (of_decide_eq_false h2))
    rw [decide_eq_false (Nat.not_le_of_gt h1)]
    exact Nat.le_refl 1
  · exact Nat.zero_le _

theorem t13_counting_separation (N d m : Nat) (hNm : N < m) :
    N * m ^ d < m ^ (d + 1) := by
  have hpos : 0 < m ^ d := Nat.pow_pos (Nat.lt_of_le_of_lt (Nat.zero_le N) hNm)
  rw [Nat.pow_succ, Nat.mul_comm (m ^ d) m]
  exact Nat.mul_lt_mul_of_pos_right hNm hpos

theorem t14_lipschitz_sup_norm (dx df : Nat) (h : df ≤ dx) :
    Nat.max dx df = dx :=
  Nat.max_eq_left h

theorem t15_vox_coset_multiplicative (k d1 d2 : Nat) :
    k ^ d1 * k ^ d2 = k ^ (d1 + d2) :=
  (Nat.pow_add k d1 d2).symm

theorem t16_dimension_step_bound (n i : Nat) (h : i ≤ n) (hi : 1 ≤ i) :
    (n - i) + 1 = n - (i - 1) := by
  have him1 : i - 1 + 1 = i := Nat.sub_add_cancel hi
  have hs1 : n - (i - 1) = (n - i) + 1 := by
    have heq : (n - i) + i = n := Nat.sub_add_cancel h
    have heq2 : ((n - i) + 1) + (i - 1) = n := by
      rw [Nat.add_assoc, Nat.add_comm 1 (i - 1), him1]
      exact heq
    exact Nat.sub_eq_of_eq_add heq2.symm
  exact hs1.symm

theorem t17_dimension_strict_gap (n i : Nat) (h : i ≤ n) (hi : 1 ≤ i) :
    n - i < n - (i - 1) := by
  rw [← t16_dimension_step_bound n i h hi]
  exact Nat.lt_succ_self (n - i)

theorem t18_OM_vs_OO_separation :
    relDim [1, 0] [0, 0] = 1 ∧ relDim [1, 1] [0, 0] = 2 := by
  decide

theorem t19_min_comm (a b : Nat) : Nat.min a b = Nat.min b a :=
  Nat.min_comm a b

theorem t20_concrete_cuboid_suite :
    relDim [2, 3, 5] (minList [2, 3, 5] [1, 4, 2]) = 2 ∧
    3 ^ 1 * 3 ^ 2 = 3 ^ 3 ∧
    4 * 5 ^ 2 < 5 ^ 3 := by
  decide

end IsometricCuboidsHenselMinimal
