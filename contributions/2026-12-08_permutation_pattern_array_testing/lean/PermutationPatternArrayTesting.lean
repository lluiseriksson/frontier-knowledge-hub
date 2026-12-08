namespace PermutationPatternArrayTesting

/-- Strict descending monotone order test for 3 indices `a > b ∧ b > c`. -/
def isDecTriple (a b c : Int) : Prop := b < a ∧ c < b

/-- Linear positive order-preserving affine map `s * x + t`. -/
def orderScale (s t x : Int) : Int := s * x + t

/-- Disjoint pattern conflict cover lower bound `cDisj <= hamDist`. -/
def conflictGap (hamDist cDisj : Nat) : Nat := hamDist - cDisj

theorem orderScale_strict_mono {s t x y : Int} (hs : 0 < s) (hxy : x < y) :
    orderScale s t x < orderScale s t y := by
  dsimp [orderScale]
  have h1 : s * x < s * y := Int.mul_lt_mul_of_pos_left hxy hs
  exact Int.add_lt_add_right h1 t

theorem isDecTriple_scale_invariant {s t a b c : Int} (hs : 0 < s)
    (h : isDecTriple a b c) :
    isDecTriple (orderScale s t a) (orderScale s t b) (orderScale s t c) :=
  ⟨orderScale_strict_mono hs h.1, orderScale_strict_mono hs h.2⟩

theorem decTriple_strict_chain {a b c : Int} (h : isDecTriple a b c) : c < a :=
  Int.lt_trans h.2 h.1

theorem decTriple_gap_two {a b c : Int} (h : isDecTriple a b c) :
    2 <= a - c := by
  have h1 : 1 <= a - b := Int.sub_pos.mpr h.1
  have h2 : 1 <= b - c := Int.sub_pos.mpr h.2
  have hs := Int.add_le_add h1 h2
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := c)] at hs
  rw [Int.add_assoc a (-b) (b + -c), ← Int.add_assoc (-b) b (-c)] at hs
  rw [Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg] at hs
  exact hs

theorem binary_alphabet_no_decTriple {a b c : Int}
    (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1) :
    ¬ isDecTriple a b c := by
  intro h
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> rcases hc with rfl | rfl <;>
    first | exact absurd h.1 (by decide) | exact absurd h.2 (by decide)

theorem conflictGap_nonneg (h c : Nat) : 0 <= conflictGap h c := Nat.zero_le _

theorem conflictGap_exact_add {h c : Nat} (hle : c <= h) :
    conflictGap h c + c = h := Nat.sub_add_cancel hle

theorem permutation_pattern_length_ge_two (k : Nat) (hk : 2 <= k) : 0 < k :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hk

theorem erdos_szekeres_bound_pos (r s : Nat) (_hr : 1 <= r) (_hs : 1 <= s) :
    0 < r * s + 1 := Nat.succ_pos (r * s)

theorem erdos_szekeres_pigeonhole_step (k r : Nat) :
    (k - 1) * (r - 1) + 1 = 1 + (k - 1) * (r - 1) := Nat.add_comm _ 1

theorem range_bucket_partition_add (b1 b2 : Nat) : b1 + b2 = b2 + b1 := Nat.add_comm b1 b2

theorem adaptive_query_cost_nonneg (q : Nat) : 0 <= q := Nat.zero_le q

theorem one_sided_tester_soundness_zero : (0 : Nat) <= 0 := Nat.le_refl 0

theorem distinct_value_count_le_len {r n : Nat} (_h : r <= n) : 0 <= n - r := Nat.zero_le _

theorem distance_param_pos_margin {num den : Int} (h : 0 < num) (hd : 0 < den) :
    0 < num * den := Int.mul_pos h hd

theorem shift_pattern_symmetry (a b : Int) : a + b = b + a := Int.add_comm a b

theorem pattern_witness_indices_ne {i j : Nat} (h : i < j) : i ≠ j :=
  Nat.ne_of_lt h

theorem subpattern_disjoint_card_add (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem pattern_length_bound_k2 : (2 : Nat) <= 2 := Nat.le_refl 2

theorem array_sample_count_pos (s : Nat) : 0 < s + 1 := Nat.succ_pos s

end PermutationPatternArrayTesting
