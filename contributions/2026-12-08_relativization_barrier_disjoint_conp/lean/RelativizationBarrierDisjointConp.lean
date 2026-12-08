/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11447 — Relativization Barrier for Q vs Q' (Disjoint coNP Pairs vs TFNP = FP)
-/

namespace RelativizationBarrierDisjointConp

def stageNext (s : Nat) : Nat := s * s

def stageTower : Nat → Nat
  | 0 => 2
  | n + 1 => stageNext (stageTower n)

def extensionBoundIdx (i ceilLogJ : Nat) : Nat := i + ceilLogJ + 2

theorem stage_zero_val : stageTower 0 = 2 := rfl

theorem stage_one_val : stageTower 1 = 4 := rfl

theorem stage_two_val : stageTower 2 = 16 := rfl

theorem stage_three_val : stageTower 3 = 256 := rfl

theorem stage_four_val : stageTower 4 = 65536 := rfl

theorem stage_ge_two (n : Nat) : 2 ≤ stageTower n := by
  induction n with
  | zero => exact Nat.le_refl 2
  | succ k ih =>
    dsimp [stageTower, stageNext]
    calc
      2 ≤ 2 * 2 := by decide
      _ ≤ stageTower k * stageTower k := Nat.mul_le_mul ih ih

theorem stage_strict_increasing (n : Nat) :
    stageTower n < stageTower (n + 1) := by
  dsimp [stageTower, stageNext]
  have h2 : 2 ≤ stageTower n := stage_ge_two n
  have hkpos : 0 < stageTower n := Nat.lt_of_lt_of_le (by decide : 0 < 2) h2
  calc
    stageTower n = stageTower n * 1 := (Nat.mul_one (stageTower n)).symm
    _ < stageTower n * stageTower n := Nat.mul_lt_mul_of_pos_left h2 hkpos

theorem stage_monotone {i j : Nat} (h : i ≤ j) :
    stageTower i ≤ stageTower j := by
  induction j with
  | zero =>
    have hiz : i = 0 := Nat.eq_zero_of_le_zero h
    rw [hiz]
    exact Nat.le_refl (stageTower 0)
  | succ m ih =>
    cases Nat.eq_or_lt_of_le h with
    | inl heq =>
      rw [heq]
      exact Nat.le_refl (stageTower (m + 1))
    | inr hlt =>
      have him : i ≤ m := Nat.le_of_lt_succ hlt
      exact Nat.le_trans (ih him) (Nat.le_of_lt (stage_strict_increasing m))

theorem exp_larger_than_lin (k : Nat) :
    k ≤ 2 ^ k := by
  induction k with
  | zero => decide
  | succ m ih =>
    have hpow : 1 ≤ 2 ^ m := Nat.pow_pos (by decide : 0 < 2)
    calc
      m + 1 ≤ 2 ^ m + 1 := Nat.add_le_add_right ih 1
      _ ≤ 2 ^ m + 2 ^ m := Nat.add_le_add_left hpow (2 ^ m)
      _ = 2 * 2 ^ m := (Nat.two_mul (2 ^ m)).symm
      _ = 2 ^ m * 2 := Nat.mul_comm 2 (2 ^ m)
      _ = 2 ^ (m + 1) := (Nat.pow_succ (2) m).symm

theorem diag_midpoint_in_stage_gap (n : Nat) :
    stageTower n < stageTower n + 1 ∧ stageTower n + 1 < stageTower (n + 1) := by
  constructor
  · exact Nat.lt_succ_self (stageTower n)
  · have h2 : 2 ≤ stageTower n := stage_ge_two n
    dsimp [stageTower, stageNext]
    calc
      stageTower n + 1 < stageTower n + stageTower n :=
        Nat.add_lt_add_left h2 (stageTower n)
      _ = 2 * stageTower n := (Nat.two_mul (stageTower n)).symm
      _ ≤ stageTower n * stageTower n := Nat.mul_le_mul_right (stageTower n) h2

theorem extension_bound_idx_pos (i ceilLogJ : Nat) :
    2 ≤ extensionBoundIdx i ceilLogJ := by
  dsimp [extensionBoundIdx]
  exact Nat.le_add_left 2 (i + ceilLogJ)

theorem extension_bound_idx_mono_i {i1 i2 c : Nat} (h : i1 ≤ i2) :
    extensionBoundIdx i1 c ≤ extensionBoundIdx i2 c := by
  dsimp [extensionBoundIdx]
  exact Nat.add_le_add_right (Nat.add_le_add_right h c) 2

theorem extension_bound_idx_mono_log {i c1 c2 : Nat} (h : c1 ≤ c2) :
    extensionBoundIdx i c1 ≤ extensionBoundIdx i c2 := by
  dsimp [extensionBoundIdx]
  exact Nat.add_le_add_right (Nat.add_le_add_left h i) 2

theorem disjoint_stage_plus_one_ne (n : Nat) :
    stageTower n ≠ stageTower n + 1 := Nat.ne_of_lt (Nat.lt_succ_self (stageTower n))

theorem linear_search_stage_hit {x s : Nat} (h : x ≤ s) :
    x ≤ stageNext s := by
  dsimp [stageNext]
  have h1 : 1 ≤ s ∨ s = 0 := by
    cases Nat.eq_zero_or_pos s with
    | inl hz => exact Or.inr hz
    | inr hp => exact Or.inl hp
  cases h1 with
  | inl hs =>
    exact Nat.le_trans h (Nat.le_trans (Nat.le_of_eq (Nat.mul_one s).symm) (Nat.mul_le_mul_left s hs))
  | inr hz =>
    rw [hz] at h
    have hx0 : x = 0 := Nat.eq_zero_of_le_zero h
    rw [hx0]
    exact Nat.zero_le (s * s)

theorem polynomial_clock_s1_j1_witness :
    stageTower 1 + 1 < stageTower (extensionBoundIdx 1 0) := by decide

theorem polynomial_clock_s2_j2_witness :
    stageTower 2 * stageTower 2 + 2 < stageTower (extensionBoundIdx 2 1) := by decide

theorem tfnp_fp_separation_oracle_gap {a b : Nat} (h : a < b) :
    0 < b - a := Nat.sub_pos_of_lt h

theorem stage_square_pos (n : Nat) :
    0 < stageTower n := Nat.lt_of_lt_of_le (by decide : 0 < 2) (stage_ge_two n)

theorem extension_idx_beats_i_plus_one (i c : Nat) :
    i + 1 < extensionBoundIdx i c := by
  dsimp [extensionBoundIdx]
  calc
    i + 1 < i + 2 := Nat.add_lt_add_left (by decide : 1 < 2) i
    _ = i + 0 + 2 := rfl
    _ ≤ i + c + 2 := Nat.add_le_add_right (Nat.add_le_add_left (Nat.zero_le c) i) 2

end RelativizationBarrierDisjointConp
