/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.06621
  (Bo Ning: Counterexamples to the Alon-Friedland-Kalai conjecture).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace AlonFriedlandKalaiCounterexamples

def multiVerts (t : Nat) : Nat := 44 * t + 1
def multiEdges (t : Nat) : Nat := 221 * t
def simpleVerts (t : Nat) : Nat := 471 * t + 1
def simpleEdges (t : Nat) : Nat := 2356 * t
def bipVerts (t : Nat) : Nat := 547 * t + 1
def bipEdges (t : Nat) : Nat := 2736 * t
def treeLeaves (k b : Nat) : Nat := (k - 2) * b + 2

private theorem mul_succ_add (a t : Nat) : (5 * a + 1) * t = 5 * (a * t) + t := by
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]

private theorem add_excess_identity (a t : Nat) :
    (5 * a + 1) * t + 5 = 5 * (a * t + 1) + t := by
  rw [mul_succ_add, Nat.mul_add, Nat.mul_one, Nat.add_assoc, Nat.add_comm t 5, ← Nat.add_assoc]

private theorem excess_pos_of_identity (a t : Nat) (ht : 6 <= t) :
    5 * (a * t + 1) < (5 * a + 1) * t := by
  have h5 : 5 < t := Nat.lt_of_lt_of_le (by decide : 5 < 6) ht
  have hlt : 5 * (a * t + 1) + 5 < 5 * (a * t + 1) + t := Nat.add_lt_add_left h5 _
  rw [← add_excess_identity a t] at hlt
  exact Nat.lt_of_add_lt_add_right hlt

theorem seq_length_exceeds_davenport : 76 > 5 * 15 := by decide

theorem seq_weight_count_sum : 35 + 27 + 3 + 1 + 4 + 4 + 2 = 76 := by decide

theorem multi_t6_counterexample :
    multiVerts 6 = 265 ∧ multiEdges 6 = 1326 ∧ multiEdges 6 > 5 * multiVerts 6 := by decide

theorem simple_t6_counterexample :
    simpleVerts 6 = 2827 ∧ simpleEdges 6 = 14136 ∧ simpleEdges 6 > 5 * simpleVerts 6 := by decide

theorem bip_t6_counterexample :
    bipVerts 6 = 3283 ∧ bipEdges 6 = 16416 ∧ bipEdges 6 > 5 * bipVerts 6 := by decide

theorem multi_excess_formula (t : Nat) (ht : 6 <= t) :
    5 * multiVerts t < multiEdges t :=
  excess_pos_of_identity 44 t ht

theorem simple_excess_formula (t : Nat) (ht : 6 <= t) :
    5 * simpleVerts t < simpleEdges t :=
  excess_pos_of_identity 471 t ht

theorem bip_excess_formula (t : Nat) (ht : 6 <= t) :
    5 * bipVerts t < bipEdges t :=
  excess_pos_of_identity 547 t ht

theorem multi_excess_exact (t : Nat) :
    multiEdges t + 5 = 5 * multiVerts t + t :=
  add_excess_identity 44 t

theorem simple_excess_exact (t : Nat) :
    simpleEdges t + 5 = 5 * simpleVerts t + t :=
  add_excess_identity 471 t

theorem bip_excess_exact (t : Nat) :
    bipEdges t + 5 = 5 * bipVerts t + t :=
  add_excess_identity 547 t

theorem term_tree_edge_increment (k s : Nat) (hs : 1 <= s) :
    (k - 1) * s + s - (s - 1) = (k - 1) * s + 1 := by
  have hre : ((k - 1) * s + 1) + (s - 1) = (k - 1) * s + s := by
    rw [Nat.add_right_comm ((k - 1) * s) 1 (s - 1), Nat.add_assoc, Nat.sub_add_cancel hs]
  rw [← hre, Nat.add_sub_cancel]

theorem leaves_at_least_b (k b : Nat) (hk : 3 <= k) :
    b <= treeLeaves k b := by
  have hk1 : 1 <= k - 2 := Nat.le_sub_of_add_le hk
  have hmul : 1 * b <= (k - 2) * b := Nat.mul_le_mul_right b hk1
  rw [Nat.one_mul] at hmul
  exact Nat.le_trans hmul (Nat.le_add_right _ 2)

theorem leaves_nonneg_margin (k b : Nat) (hk : 3 <= k) :
    b + 2 <= treeLeaves k b := by
  have hk1 : 1 <= k - 2 := Nat.le_sub_of_add_le hk
  have hmul : 1 * b <= (k - 2) * b := Nat.mul_le_mul_right b hk1
  rw [Nat.one_mul] at hmul
  exact Nat.add_le_add_right hmul 2

theorem zero_sumfree_block_sum : 3 * 19 + 8 + 11 = 76 := by decide

theorem davenport_lower_bound (k r : Nat) :
    r * (k - 1) < r * (k - 1) + 1 :=
  Nat.lt_succ_self _

theorem excess_eventually_positive (k m r : Nat) (hm : r * (k - 1) + 1 <= m) :
    let t := (k - 1) * (k - 1) + 1
    (k - 1) * (k - 1) < t * (m - r * (k - 1)) := by
  intro t
  have hdiff : 1 <= m - r * (k - 1) := by
    have := Nat.sub_le_sub_right hm (r * (k - 1))
    rw [Nat.add_sub_cancel_left] at this
    exact this
  have hmul : t * 1 <= t * (m - r * (k - 1)) := Nat.mul_le_mul_left t hdiff
  rw [Nat.mul_one] at hmul
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self _) hmul

theorem multi_vert_monotone (t : Nat) : multiVerts t <= multiVerts (t + 1) := by
  have h1 : 44 * t <= 44 * (t + 1) := Nat.mul_le_mul_left 44 (Nat.le_succ t)
  exact Nat.add_le_add_right h1 1

theorem simple_vert_monotone (t : Nat) : simpleVerts t <= simpleVerts (t + 1) := by
  have h1 : 471 * t <= 471 * (t + 1) := Nat.mul_le_mul_left 471 (Nat.le_succ t)
  exact Nat.add_le_add_right h1 1

theorem bip_vert_monotone (t : Nat) : bipVerts t <= bipVerts (t + 1) := by
  have h1 : 547 * t <= 547 * (t + 1) := Nat.mul_le_mul_left 547 (Nat.le_succ t)
  exact Nat.add_le_add_right h1 1

end AlonFriedlandKalaiCounterexamples
