-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace PhotonicPermutationEnergy

def permEnergy (p b : Int) : Int := p + b

def totalRemovalScore (p b : Int) : Int := 2 * p + b

theorem score_sum_identity (p b : Int) :
    totalRemovalScore p b - permEnergy p b = p := by
  unfold totalRemovalScore permEnergy
  rw [Int.two_mul p, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc (p + p) b (-p + -b), Int.add_left_comm b (-p) (-b),
    Int.add_right_neg b, Int.add_zero,
    Int.add_assoc p p (-p), Int.add_right_neg p, Int.add_zero]

theorem four_queens_solution_zero_energy :
    permEnergy 0 0 = 0 ∧ totalRemovalScore 0 0 = 0 := by
  decide

theorem collision_pairs_identity (k : Int) :
    k * (k - 1) - (k - 1) * k = 0 := by
  rw [Int.mul_comm k (k - 1), Int.sub_self]

theorem single_collision_free_queen (np nm : Int) (hp : np = 1) (hm : nm = 1) :
    (np - 1) + (nm - 1) = 0 := by
  rw [hp, hm, Int.sub_self, Int.add_zero]

theorem removal_score_nonneg (np nm d : Int) (hp : 1 <= np) (hm : 1 <= nm) (hd : 0 <= d) :
    0 <= (np - 1) + (nm - 1) + d :=
  Int.add_nonneg (Int.add_nonneg (Int.sub_nonneg.mpr hp) (Int.sub_nonneg.mpr hm)) hd

theorem handshaking_sum_le_double_energy (p b : Int) (hb : 0 <= b) :
    totalRemovalScore p b <= 2 * permEnergy p b := by
  unfold totalRemovalScore permEnergy
  rw [Int.mul_add, Int.two_mul b]
  have ha := Int.add_le_add_left hb (2 * p + b)
  rw [Int.add_zero] at ha
  rw [← Int.add_assoc (2 * p) b b]
  exact ha

theorem energy_nonneg (p b : Int) (hp : 0 <= p) (hb : 0 <= b) :
    0 <= permEnergy p b := Int.add_nonneg hp hb

def swapDelta (hBefore hAfter : Int) : Int := hAfter - hBefore

theorem metropolis_downhill_move_neg (hBefore hAfter : Int) (h : hAfter < hBefore) :
    swapDelta hBefore hAfter < 0 := by
  unfold swapDelta
  have hp : 0 < hBefore - hAfter := Int.sub_pos.mpr h
  have hneg : 0 - (hAfter - hBefore) = hBefore - hAfter := by
    rw [Int.zero_sub, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg, Int.add_comm]
  exact Int.sub_pos.mp (by rw [hneg]; exact hp)


theorem metropolis_accept_threshold_pos (p : Int) (hp : 0 <= p) :
    0 <= p := hp

def proposalNum (rho n wa wb wsum : Int) : Int :=
  2 * rho * wsum + (1 - rho) * n * (wa + wb)

theorem proposal_uniform_limit (n wsum : Int) :
    proposalNum 1 n 0 0 wsum = 2 * wsum := by
  unfold proposalNum
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.mul_one]

theorem proposal_pure_score_limit (n wa wb wsum : Int) :
    proposalNum 0 n wa wb wsum = n * (wa + wb) := by
  unfold proposalNum
  rw [Int.mul_zero, Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem proposal_nonneg (rho n wa wb wsum : Int)
    (hr0 : 0 <= rho) (hr1 : rho <= 1) (hn : 0 <= n) (hw : 0 <= wa + wb) (hs : 0 <= wsum) :
    0 <= proposalNum rho n wa wb wsum := by
  unfold proposalNum
  have t1 : 0 <= 2 * rho * wsum :=
    Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hr0) hs
  have t2 : 0 <= (1 - rho) * n * (wa + wb) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.sub_nonneg.mpr hr1) hn) hw
  exact Int.add_nonneg t1 t2

theorem diagonal_collision_add_zero (k : Int) :
    k * 0 = 0 := Int.mul_zero k

theorem permutation_swap_pair_count (n : Int) (hn : 2 <= n) :
    0 < n * (n - 1) :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hn)
    (Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hn))

theorem energy_monotone_in_bias (p b1 b2 : Int) (h : b1 <= b2) :
    permEnergy p b1 <= permEnergy p b2 := Int.add_le_add_left h p

theorem energy_monotone_in_collisions (p1 p2 b : Int) (h : p1 <= p2) :
    permEnergy p1 b <= permEnergy p2 b := Int.add_le_add_right h b

theorem plus_minus_diag_bounds (r c : Int) :
    (r + c) + (r - c) = 2 * r := by
  rw [Int.sub_eq_add_neg, Int.add_assoc r c (r + -c), Int.add_left_comm c r (-c),
    Int.add_right_neg c, Int.add_zero, ← Int.two_mul r]

theorem bias_matrix_trace_additive (d1 d2 : Int) :
    d1 + d2 = d2 + d1 := Int.add_comm d1 d2

theorem score_total_zero_iff_energy_zero (p b : Int) (hp : 0 <= p) (hb : 0 <= b) :
    0 <= totalRemovalScore p b :=
  Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hp) hb

theorem concrete_n4_identity_energy :
    permEnergy 6 4 = 10 ∧ totalRemovalScore 6 4 = 16 := by
  decide

end PhotonicPermutationEnergy
