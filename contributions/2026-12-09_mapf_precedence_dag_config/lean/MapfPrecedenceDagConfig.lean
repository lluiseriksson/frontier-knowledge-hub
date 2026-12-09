/-
  arXiv:2612.10390 — Scalable Configuration-Search Framework for MAPF with Precedence Constraints
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MapfPrecedenceDagConfig

def remainingEvents (m k : Int) : Int := m - k
def advanceProgress (k inc : Int) : Int := k + inc
def configSum (k1 k2 : Int) : Int := k1 + k2

theorem remaining_events_nonneg {m k : Int} (h : k <= m) : 0 <= remainingEvents m k :=
  Int.sub_nonneg.mpr h

theorem advance_progress_monotone {k inc : Int} (hi : 0 <= inc) :
    k <= advanceProgress k inc := Int.le_add_of_nonneg_right hi

theorem advance_reduces_remaining (m k : Int) :
    remainingEvents m (k + 1) < remainingEvents m k := by
  unfold remainingEvents
  have s1 : m - (k + 1) = m + -(k + 1) := Int.sub_eq_add_neg
  have s2 : m - k = m + -k := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add]
  have hn : -k + -1 < -k + 0 := Int.add_lt_add_left (by decide : (-1 : Int) < 0) (-k)
  rw [Int.add_zero] at hn
  exact Int.add_lt_add_left hn m

theorem completion_zero_remaining (m : Int) : remainingEvents m m = 0 := Int.sub_self m

theorem precedence_chain_strict {tu tv tw : Int} (h1 : tu < tv) (h2 : tv < tw) :
    tu < tw := Int.lt_trans h1 h2

theorem precedence_strict_step {tu tv : Int} (h : tu + 1 <= tv) : tu < tv :=
  Int.lt_of_lt_of_le (Int.lt_add_of_pos_right tu (by decide : (0 : Int) < 1)) h

theorem config_sum_comm (k1 k2 : Int) : configSum k1 k2 = configSum k2 k1 :=
  Int.add_comm k1 k2

theorem agent_event_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem transition_cost_shift (c1 c2 bias : Int) : (c1 + bias) - (c2 + bias) = c1 - c2 := by
  have ha : (c1 + bias) - (c2 + bias) = (c1 + bias) + -(c2 + bias) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 bias (-c2 + -bias)]
  rw [Int.add_comm (-c2) (-bias), ← Int.add_assoc bias (-bias) (-c2), Int.add_right_neg, Int.zero_add]

theorem wait_cost_zero (k : Int) : 0 * k = 0 := Int.zero_mul k

theorem priority_sq_even (p : Int) : (-p) * (-p) = p * p := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem event_horizon_split (done rem tot : Int) (h : done + rem = tot) (hr : 0 <= rem) :
    done <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem heuristic_scale_monotone {h1 h2 w : Int} (hh : h1 <= h2) (hw : 0 <= w) :
    h1 * w <= h2 * w := Int.mul_le_mul_of_nonneg_right hh hw

theorem dag_node_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem donation_cancel_zero (d : Int) : d + -d = 0 := Int.add_right_neg d

theorem urgency_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem state_space_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem path_cost_add_pos {c1 c2 : Int} (h1 : 0 < c1) (h2 : 0 < c2) : 0 < c1 + c2 :=
  Int.add_pos h1 h2

theorem goal_dwell_gap {t1 t2 : Int} (h : t1 <= t2) : 0 <= t2 - t1 := Int.sub_nonneg.mpr h

theorem mapf_pc_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) : c1 <= cap :=
  Int.le_trans h1 h2

end MapfPrecedenceDagConfig
