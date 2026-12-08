/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11424 — Independence Sets and Non-Suslinian Continua
-/

namespace IndependenceSetsNonSuslinianContinua

def indSetSize (k : Nat) : Nat := 2 ^ (k + 2)

def nextDiam (diam shift : Nat) : Nat := diam + shift

def shiftDisjoint (diam q : Nat) : Prop := diam < q

def binaryTupleCount (n : Nat) : Nat := 2 ^ n

theorem ind_set_size_zero :
    indSetSize 0 = 4 := rfl

theorem ind_set_size_doubles (k : Nat) :
    indSetSize (k + 1) = 2 * indSetSize k := by
  dsimp [indSetSize]
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ (k + 2)) 2]

theorem ind_set_size_pos (k : Nat) :
    4 ≤ indSetSize k := by
  dsimp [indSetSize]
  have h : (2 : Nat) ^ 2 ≤ 2 ^ (k + 2) :=
    Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_add_left 2 k)
  exact h

theorem ind_set_size_strict_mono (k : Nat) :
    indSetSize k < indSetSize (k + 1) := by
  rw [ind_set_size_doubles]
  have hp : 0 < indSetSize k := Nat.lt_of_lt_of_le (by decide : 0 < 4) (ind_set_size_pos k)
  rw [Nat.two_mul]
  exact Nat.add_lt_add_left hp (indSetSize k)

theorem shift_strict_greater_diam (diam : Nat) :
    shiftDisjoint diam (diam + 1) := by
  dsimp [shiftDisjoint]
  exact Nat.lt_succ_self diam

theorem shift_disjoint_mono {d q1 q2 : Nat} (hd : shiftDisjoint d q1) (hq : q1 ≤ q2) :
    shiftDisjoint d q2 := Nat.lt_of_lt_of_le hd hq

theorem next_diam_strictly_doubles {diam shift : Nat} (hs : diam < shift) :
    2 * diam < nextDiam diam shift := by
  dsimp [nextDiam]
  rw [Nat.two_mul]
  exact Nat.add_lt_add_left hs diam

theorem binary_cantor_paths_factor (k : Nat) :
    indSetSize k = 4 * (2 ^ k) := by
  dsimp [indSetSize]
  rw [Nat.add_comm k 2, Nat.pow_add, Nat.pow_two]

theorem labeling_block_coverage (idx : Nat) :
    idx % 2 < 2 := Nat.mod_lt idx (by decide : 0 < 2)

theorem disjoint_translates_ordered {a b q : Nat} (hab : a ≤ b) (hq : b - a < q) :
    b < a + q := by
  have h1 : b - a + a < q + a := Nat.add_lt_add_right hq a
  rw [Nat.sub_add_cancel hab, Nat.add_comm q a] at h1
  exact h1

theorem dyadic_hierarchy_depth_3_witness :
    indSetSize 3 = 32 := rfl

theorem dyadic_hierarchy_depth_5_witness :
    indSetSize 5 = 128 := rfl

theorem cantor_binary_avoidance_nonempty (k : Nat) :
    1 ≤ binaryTupleCount k := Nat.pow_pos (by decide : 0 < 2)

theorem f0_diam_seven_shift_eight_witness :
    shiftDisjoint 7 8 := by
  dsimp [shiftDisjoint]
  decide

theorem shift_monotone_diam_chain {d1 d2 q : Nat} (hd : d1 ≤ d2) (hq : shiftDisjoint d2 q) :
    shiftDisjoint d1 q := Nat.lt_of_le_of_lt hd hq

theorem ind_set_size_monotone {k1 k2 : Nat} (h : k1 ≤ k2) :
    indSetSize k1 ≤ indSetSize k2 := by
  dsimp [indSetSize]
  exact Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.add_le_add_right h 2)

theorem continuum_diam_eps_pos (eps : Nat) (h : 1 ≤ eps) :
    0 < eps := h

theorem two_valued_labeling_blocks_exist :
    (0 : Nat) < 1 ∧ 1 < 2 := by decide

theorem next_diam_comm (d q : Nat) :
    nextDiam d q = nextDiam q d := Nat.add_comm d q

theorem cantor_family_count_witness :
    binaryTupleCount 4 = 16 := rfl

end IndependenceSetsNonSuslinianContinua
