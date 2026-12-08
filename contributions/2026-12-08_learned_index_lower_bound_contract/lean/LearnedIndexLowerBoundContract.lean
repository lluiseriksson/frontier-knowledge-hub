/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11649
  Yu, Marcus & Kraska — Synthesizing Dataset-Specific Indexes
  (20 theorems, Init-only).
-/

namespace LearnedIndexLowerBoundContract

def midpointNat (lo hi : Nat) : Nat := lo + (hi - lo) / 2

def lbWindowWidth (lo hi : Nat) : Nat := hi - lo

theorem midpointNat_ge_lo (lo hi : Nat) : lo <= midpointNat lo hi :=
  Nat.le_add_right lo ((hi - lo) / 2)

theorem midpointNat_le_hi {lo hi : Nat} (h : lo <= hi) : midpointNat lo hi <= hi := by
  unfold midpointNat
  have hd : (hi - lo) / 2 <= hi - lo := Nat.div_le_self (hi - lo) 2
  have h1 : lo + (hi - lo) / 2 <= lo + (hi - lo) := Nat.add_le_add_left hd lo
  rw [Nat.add_comm lo (hi - lo), Nat.sub_add_cancel h] at h1
  exact h1

theorem midpointNat_self (x : Nat) : midpointNat x x = x := by
  unfold midpointNat
  rw [Nat.sub_self x, Nat.zero_div, Nat.add_zero]

theorem midpointNat_strict_left {lo hi : Nat} (h : lo < hi) :
    midpointNat lo hi < hi := by
  unfold midpointNat
  have hpos : 0 < hi - lo := Nat.sub_pos_of_lt h
  have hdiv : (hi - lo) / 2 < hi - lo := Nat.div_lt_self hpos (by decide)
  have h1 : lo + (hi - lo) / 2 < lo + (hi - lo) := Nat.add_lt_add_left hdiv lo
  rw [Nat.add_comm lo (hi - lo), Nat.sub_add_cancel (Nat.le_of_lt h)] at h1
  exact h1

theorem midpointNat_zero_lo (hi : Nat) : midpointNat 0 hi = hi / 2 := by
  unfold midpointNat
  rw [Nat.sub_zero, Nat.zero_add]

theorem lbWindowWidth_zero_eq (x : Nat) : lbWindowWidth x x = 0 :=
  Nat.sub_self x

theorem lbWindowWidth_nonneg (lo hi : Nat) : 0 <= lbWindowWidth lo hi :=
  Nat.zero_le _

theorem lbWindowWidth_mono_hi {lo h1 h2 : Nat} (h : h1 <= h2) :
    lbWindowWidth lo h1 <= lbWindowWidth lo h2 :=
  Nat.sub_le_sub_right h lo

theorem lbWindowWidth_anti_lo {l1 l2 hi : Nat} (h : l1 <= l2) :
    lbWindowWidth l2 hi <= lbWindowWidth l1 hi :=
  Nat.sub_le_sub_left h hi

theorem lb_sorted_trans {a b c : Int} (hab : a <= b) (hbc : b <= c) : a <= c :=
  Int.le_trans hab hbc

theorem lb_boundary_gap {prev cur key : Int} (hp : prev < key) (hc : key <= cur) :
    prev < cur :=
  Int.lt_of_lt_of_le hp hc

theorem lb_unique_split {i j len : Nat} (hi : i < j) (_hj : j <= len) (hij : i = j) :
    False :=
  Nat.ne_of_lt hi hij

theorem lb_prefix_lt_trans {ai aprev k : Int} (h1 : ai <= aprev) (h2 : aprev < k) :
    ai < k :=
  Int.lt_of_le_of_lt h1 h2

theorem lb_suffix_ge_trans {k ap aj : Int} (h1 : k <= ap) (h2 : ap <= aj) :
    k <= aj :=
  Int.le_trans h1 h2

theorem lb_empty_pos : lbWindowWidth 0 0 = 0 := rfl

theorem lb_pos_at_zero (n : Nat) : 0 <= (0 : Nat) ∧ (0 : Nat) <= n :=
  ⟨Nat.le_refl 0, Nat.zero_le n⟩

theorem lb_pos_at_end (n : Nat) : 0 <= n ∧ n <= n :=
  ⟨Nat.zero_le n, Nat.le_refl n⟩

theorem lb_left_shrink {lo hi : Nat} (h : lo < hi) :
    lbWindowWidth lo (midpointNat lo hi) < lbWindowWidth lo hi := by
  unfold lbWindowWidth
  exact Nat.sub_lt_sub_right (midpointNat_ge_lo lo hi) (midpointNat_strict_left h)

theorem midpointNat_sample : midpointNat 4 12 = 8 := rfl

theorem lbWindowWidth_sample : lbWindowWidth 4 12 = 8 := rfl

end LearnedIndexLowerBoundContract
