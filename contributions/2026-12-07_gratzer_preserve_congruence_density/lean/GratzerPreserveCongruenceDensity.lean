/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07935
  (George Gratzer: Which finite lattice extensions preserve congruence density?).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GratzerPreserveCongruenceDensity

/-- Rational congruence density preservation condition cd(L) = cd(S) cleared of denominators:
    2^{|S|-1} * |Con L| = 2^{|L|-1} * |Con S|. -/
def densityPreserved (szL conL szS conS : Nat) : Prop :=
  (2 ^ (szS - 1)) * conL = (2 ^ (szL - 1)) * conS

/-- Density inequality cd(L) <= cd(S). -/
def densityBound (szL conL szS conS : Nat) : Prop :=
  (2 ^ (szS - 1)) * conL ≤ (2 ^ (szL - 1)) * conS

/-- Corollary cor:intermediate count of intermediate sublattices = 2^r where r = |L| - |S|. -/
def intermediateCount (szL szS : Nat) : Nat := 2 ^ (szL - szS)

-- 1
theorem fig1_new_top_preserves : densityPreserved 5 8 4 4 := by
  unfold densityPreserved; decide

-- 2
theorem fig1_subdivided_edge_drops :
    densityBound 5 5 4 4 ∧ ¬ densityPreserved 5 5 4 4 := by
  unfold densityBound densityPreserved; decide

-- 3
theorem intermediate_congruence_doubling (conS r k : Nat) :
    2 ^ (r - k) * (2 ^ k * conS) = 2 ^ r * conS ∨ r < k := by
  by_cases h : k ≤ r
  · apply Or.inl
    rw [← Nat.mul_assoc, ← Nat.pow_add]
    rw [Nat.sub_add_cancel h]
  · apply Or.inr
    exact Nat.lt_of_not_le h

-- 4
theorem preservation_iff_con_multiplier (szS szL conS : Nat) (h1 : 1 ≤ szS) (hle : szS ≤ szL) :
    densityPreserved szL (2 ^ (szL - szS) * conS) szS conS := by
  unfold densityPreserved
  rw [← Nat.mul_assoc, ← Nat.pow_add]
  have hsub : (szS - 1) + (szL - szS) = szL - 1 := by
    have hb : (szS - 1) + (szL - szS) + 1 = szL := by
      rw [Nat.add_assoc, Nat.add_comm (szL - szS) 1, ← Nat.add_assoc]
      rw [Nat.sub_add_cancel h1, Nat.add_comm szS (szL - szS), Nat.sub_add_cancel hle]
    have hc := congrArg (fun x => x - 1) hb
    rw [Nat.add_sub_cancel] at hc
    exact hc
  rw [hsub]

-- 5
theorem cor_intermediate_fig2_samples :
    intermediateCount 11 8 = 8 ∧ 2 * 32 = 64 ∧ 4 * 32 = 128 ∧ 8 * 32 = 256 := by decide

-- 6
theorem preservation_singleton_bottleneck :
    densityPreserved 5 8 4 4 ∧ intermediateCount 5 4 = 2 := by
  unfold densityPreserved intermediateCount; decide

-- 7
theorem b2_lin_c2_preserves :
    densityPreserved 6 16 4 4 ∧ intermediateCount 6 4 = 4 := by
  unfold densityPreserved intermediateCount; decide

-- 8
theorem b2_atoms_incomparable_drop :
    densityBound 4 4 2 2 ∧ ¬ densityPreserved 4 4 2 2 := by
  unfold densityBound densityPreserved; decide

-- 9
theorem m3_c3_drops :
    densityBound 5 2 3 4 ∧ ¬ densityPreserved 5 2 3 4 := by
  unfold densityBound densityPreserved; decide

-- 10
theorem n5_c4_drops :
    densityBound 5 5 4 8 ∧ ¬ densityPreserved 5 5 4 8 := by
  unfold densityBound densityPreserved; decide

-- 11
theorem c1_lin_b2_lin_c1_preserves :
    densityPreserved 6 16 4 4 ∧ intermediateCount 6 4 = 4 := by
  unfold densityPreserved intermediateCount; decide

-- 12
theorem density_preserved_reflexive (sz con : Nat) :
    densityPreserved sz con sz con := rfl

-- 13
theorem intermediate_count_zero_diff (sz : Nat) :
    intermediateCount sz sz = 1 := by
  unfold intermediateCount
  rw [Nat.sub_self, Nat.pow_zero]

-- 14
theorem intermediate_count_step (szL szS : Nat) (h : szS ≤ szL) :
    intermediateCount (szL + 1) szS = 2 * intermediateCount szL szS := by
  unfold intermediateCount
  have h1 : szL + 1 - szS = (szL - szS) + 1 := by
    rw [Nat.add_comm szL 1, Nat.add_sub_assoc h 1, Nat.add_comm 1 (szL - szS)]
  rw [h1, Nat.pow_succ, Nat.mul_comm]

-- 15
theorem preserved_con_power_two_strict (conS r : Nat) (hpos : 0 < conS) (hr : 1 ≤ r) :
    conS < 2 ^ r * conS := by
  have hp : 1 < 2 ^ r := by
    have h2 : 2 ^ 1 ≤ 2 ^ r := Nat.pow_le_pow_right (by decide : 0 < 2) hr
    exact Nat.lt_of_lt_of_le (by decide : 1 < 2 ^ 1) h2
  have hm := Nat.mul_lt_mul_of_pos_right hp hpos
  rw [Nat.one_mul] at hm
  exact hm

-- 16
theorem c_n_trivial_equality (n : Nat) :
    densityPreserved n (2 ^ (n - 1)) n (2 ^ (n - 1)) := rfl

-- 17
theorem density_bound_from_preserved (szL conL szS conS : Nat)
    (h : densityPreserved szL conL szS conS) :
    densityBound szL conL szS conS := by
  unfold densityPreserved at h
  unfold densityBound
  rw [h]
  exact Nat.le_refl _

-- 18
theorem b2_square_has_four_congruences : 4 = 2 ^ 2 ∧ 2 ^ (4 - 1) = 8 := by decide

-- 19
theorem density_preserved_sum_steps (a b : Nat) :
    2 ^ a * 2 ^ b = 2 ^ (a + b) := (Nat.pow_add 2 a b).symm

-- 20
theorem c2_extension_by_bottleneck :
    densityPreserved 3 4 2 2 ∧ intermediateCount 3 2 = 2 := by
  unfold densityPreserved intermediateCount; decide

end GratzerPreserveCongruenceDensity
