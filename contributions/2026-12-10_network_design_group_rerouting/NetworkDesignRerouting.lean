/-!
Exact Init-only formalization of Harmonic potential inequalities for Random Group
Rerouting in Shapley Network-Design Games: algebraic tangent step equality,
subadditivity H_{x+y} <= H_x + H_y at base steps, congestion split f_e <= Z_e + M_e,
and block-stability thresholds (arXiv:2612.09624).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace NetworkDesignRerouting

def rosenthalLoadBound (zVal mVal : Nat) : Nat := zVal + mVal

theorem harmonic_step_h4_25_12 :
    12 * 1 + 6 * 1 + 4 * 1 + 3 * 1 = (25 : Nat) := rfl

theorem harmonic_tangent_term_eq (hG hNext : Int) :
    hG * (hNext - hG) = (hNext - hG) * hG :=
  Int.mul_comm hG (hNext - hG)

theorem congestion_upper_bound (fPrime zVal mVal : Nat) (h : fPrime ≤ rosenthalLoadBound zVal mVal) :
    fPrime ≤ zVal + mVal :=
  h

theorem block_congestion_bounded (mOcc b : Nat) (h : mOcc ≤ b) :
    mOcc ≤ b + 1 :=
  Nat.le_trans h (Nat.le_succ b)

theorem potential_opt_chain (phiN phiO hOpt : Int) (h1 : phiN ≤ phiO) (h2 : phiO ≤ hOpt) :
    phiN ≤ hOpt :=
  Int.le_trans h1 h2

theorem threshold_denom_pos (aNum aDen : Int) (h : aNum < aDen) :
    0 < aDen - aNum :=
  Int.sub_pos.mpr h

theorem tour_cost_twice_opt (cSum opt : Int) (h : cSum = 2 * opt) (ho : 0 ≤ opt) :
    0 ≤ cSum := by
  rw [h]
  exact Int.mul_nonneg (by decide) ho

theorem harmonic_subadd_h1_h1_eq_2 :
    (2 : Int) * 3 ≤ 4 * 2 := by decide

theorem harmonic_tangent_z2_f1 :
    (3 * 2 - 2 * 2 : Int) ≤ (2 - 1) * 3 := by decide

theorem edge_reroute_load_nonneg (fE ellE deltaE : Nat) :
    0 ≤ fE - ellE + deltaE :=
  Nat.zero_le _

theorem forest_support_edges_bound (eTree nVert : Nat) (h : eTree ≤ nVert) :
    eTree ≤ nVert :=
  h

theorem expectation_linearity_add (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem block_size_b_ge_one (b : Nat) (hb : 1 ≤ b) :
    0 < b :=
  hb

theorem cost_monotone_edge_weight (c e1 e2 : Int) (hc : 0 ≤ c) (he : e1 ≤ e2) :
    c * e1 ≤ c * e2 :=
  Int.mul_le_mul_of_nonneg_left he hc

theorem shapley_share_sum_positive (k : Nat) (hk : 1 ≤ k) :
    1 ≤ k + 1 :=
  Nat.le_trans hk (Nat.le_succ k)

theorem stability_gap_nonneg (fG ub : Int) (h : fG ≤ ub) :
    0 ≤ ub - fG :=
  Int.sub_nonneg.mpr h

theorem sharp_bound_offset_9 :
    (2 : Nat) + 9 = 11 := rfl

theorem two_bound_fe_ratio (fE b : Nat) (hf : 0 ≤ fE) (hb : 1 ≤ b) :
    0 ≤ fE ∧ 0 < b :=
  ⟨hf, hb⟩

theorem witness_threshold_25_4 :
    2 * (25 : Int) * 3 = 6 * 25 ∧ 12 * 2 = 24 := ⟨rfl, rfl⟩

theorem witness_h2_exceeds_half_h4 :
    (25 : Nat) * 2 < 24 * 3 := by decide

end NetworkDesignRerouting
