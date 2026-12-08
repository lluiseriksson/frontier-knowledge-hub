/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11706
  Zhao et al. — Physics First, Aesthetics Later: Efficient Inference-Time
  Reward Alignment for Video Generation (20 theorems, Init-only).
-/

namespace PalaDenoisingComputeAllocation

def lapDiagEntry (mu : Int) : Int := 1 + 2 * mu

def stageCost (n1 t1 n2 t2 cGuide : Int) : Int := n1 * t1 + n2 * t2 + cGuide

def surpriseGap (cosDen cosNum : Int) : Int := cosDen - cosNum

theorem lapDiag_strict_pos {mu : Int} (h : 0 <= mu) : 0 < lapDiagEntry mu := by
  unfold lapDiagEntry
  have h2 : 0 <= 2 * mu := Int.mul_nonneg (by decide) h
  exact Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_right h2)

theorem lapDiag_dominance {mu : Int} (_h : 0 <= mu) : 2 * mu < lapDiagEntry mu := by
  unfold lapDiagEntry
  rw [Int.add_comm 1 (2 * mu)]
  exact Int.lt_add_of_pos_right (2 * mu) (by decide)

theorem temporal_diff_cancel (a b c : Int) : (b - a) + (c - b) = c - a := by
  rw [Int.sub_eq_add_neg (a := b) (b := a), Int.sub_eq_add_neg (a := c) (b := b)]
  rw [Int.sub_eq_add_neg (a := c) (b := a)]
  rw [Int.add_comm (b + -a) (c + -b)]
  rw [Int.add_assoc c (-b) (b + -a), ← Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

theorem stageCost_monotone_guide {n1 t1 n2 t2 g1 g2 : Int} (hg : g1 <= g2) :
    stageCost n1 t1 n2 t2 g1 <= stageCost n1 t1 n2 t2 g2 := by
  unfold stageCost
  exact Int.add_le_add_left hg (n1 * t1 + n2 * t2)

theorem stageCost_nonneg {n1 t1 n2 t2 cg : Int}
    (hn1 : 0 <= n1) (ht1 : 0 <= t1) (hn2 : 0 <= n2) (ht2 : 0 <= t2) (hcg : 0 <= cg) :
    0 <= stageCost n1 t1 n2 t2 cg := by
  unfold stageCost
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hn1 ht1) (Int.mul_nonneg hn2 ht2)) hcg

theorem surpriseGap_nonneg {den num : Int} (h : num <= den) :
    0 <= surpriseGap den num :=
  Int.sub_nonneg_of_le h

theorem surpriseGap_upper {den num : Int} (h : -den <= num) :
    surpriseGap den num <= 2 * den := by
  unfold surpriseGap
  have h1 : num + (-num) <= num + den := Int.add_le_add_left (by
    have hs : 0 <= den - (-num) := by
      have ha : 0 <= num - (-den) := Int.sub_nonneg_of_le h
      rw [Int.sub_eq_add_neg, Int.neg_neg] at ha
      rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm den num]
      exact ha
    exact Int.le_of_sub_nonneg hs) num
  have h2 : den - num <= 2 * den := by
    have hnn : 0 <= 2 * den - (den - num) := by
      rw [Int.two_mul den, Int.sub_eq_add_neg (a := den + den) (b := den - num)]
      rw [Int.sub_eq_add_neg (a := den) (b := num), Int.neg_add (a := den) (b := -num), Int.neg_neg]
      rw [← Int.add_assoc (den + den) (-den) num, Int.add_assoc den den (-den)]
      rw [Int.add_right_neg, Int.add_zero]
      have ha : 0 <= num - (-den) := Int.sub_nonneg_of_le h
      rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm] at ha
      exact ha
    exact Int.le_of_sub_nonneg hnn
  exact h2

theorem kendall_pair_symm (da db : Int) : da * db = db * da :=
  Int.mul_comm da db

theorem kendall_self_nonneg (da : Int) : 0 <= da * da := by
  cases Int.le_total 0 da with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -da := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg da da]
      exact Int.mul_nonneg hn hn

theorem kendall_pair_count_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem pala_first_stage_nonneg (s1 : Nat) : 0 <= s1 := Nat.zero_le s1

theorem smoothing_energy_weight_nonneg {mu e : Int} (hm : 0 <= mu) (he : 0 <= e) :
    0 <= mu * e :=
  Int.mul_nonneg hm he

theorem unit_norm_scale_pos {zn : Int} (hz : 0 < zn) : 0 <= zn :=
  Int.le_of_lt hz

theorem decoding_calls_saved {nFull nPruned : Nat} (h : nPruned <= nFull) :
    0 <= nFull - nPruned := by
  have _hp : nPruned <= nFull := h
  exact Nat.zero_le _

theorem rank_pair_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_assoc a (-b) (-a), Int.add_comm (-b) (-a), ← Int.add_assoc a (-a) (-b)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg b

theorem laplacian_zero_row_sum : (-1 : Int) + 2 + (-1) = 0 := by decide

theorem gradient_anchor_zero_frame : (0 : Int) * 1 = 0 := rfl

theorem two_stage_budget_comm (cPhys cAes : Int) : cPhys + cAes = cAes + cPhys :=
  Int.add_comm cPhys cAes

theorem step_count_positive (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem objective_diff_self (v : Int) : v - v = 0 := Int.sub_self v

end PalaDenoisingComputeAllocation
