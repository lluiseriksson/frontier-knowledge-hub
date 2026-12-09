/-
  arXiv:2612.10595 — Machine Learning Zero Clustering Across the Fractional Quantum Hall Transition
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FqhZeroClusteringCrossEntropy

def haldaneMix (eta v1 v3 : Int) : Int := (1 - eta) * v1 + eta * v3
def regLoss (lce halfAlpha wSq : Int) : Int := lce + halfAlpha * wSq
def cellHistNorm (c mu : Int) : Int := c - mu

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem haldane_at_zero (v1 v3 : Int) : haldaneMix 0 v1 v3 = v1 := by
  unfold haldaneMix
  rw [Int.sub_zero, Int.one_mul v1, Int.zero_mul v3, Int.add_zero]

theorem haldane_at_one (v1 v3 : Int) : haldaneMix 1 v1 v3 = v3 := by
  unfold haldaneMix
  rw [Int.sub_self (1 : Int), Int.zero_mul v1, Int.one_mul v3, Int.zero_add]

theorem haldane_diff_linear (eta v1 v3 : Int) :
    haldaneMix eta v1 v3 - v1 = eta * (v3 - v1) := by
  unfold haldaneMix
  rw [Int.sub_mul 1 eta v1, Int.one_mul v1, Int.mul_sub eta v3 v1]
  have s1 : (v1 - eta * v1) = v1 + -(eta * v1) := Int.sub_eq_add_neg
  have s2 : eta * v3 - eta * v1 = eta * v3 + -(eta * v1) := Int.sub_eq_add_neg
  rw [s1, s2, Int.add_comm v1 (-(eta * v1))]
  rw [Int.add_assoc (-(eta * v1)) v1 (eta * v3), Int.add_comm v1 (eta * v3)]
  rw [← Int.add_assoc (-(eta * v1)) (eta * v3) v1, Int.add_comm (-(eta * v1)) (eta * v3)]
  exact Int.add_sub_cancel (eta * v3 + -(eta * v1)) v1

theorem haldane_monotone_eta {eta1 eta2 v1 v3 : Int} (he : eta1 <= eta2) (hv : v1 <= v3) :
    haldaneMix eta1 v1 v3 <= haldaneMix eta2 v1 v3 := by
  have h1 : haldaneMix eta1 v1 v3 = v1 + eta1 * (v3 - v1) := by
    have ha := congrArg (fun z => z + v1) (haldane_diff_linear eta1 v1 v3)
    rw [Int.sub_add_cancel] at ha
    rw [Int.add_comm (eta1 * (v3 - v1)) v1] at ha
    exact ha
  have h2 : haldaneMix eta2 v1 v3 = v1 + eta2 * (v3 - v1) := by
    have ha := congrArg (fun z => z + v1) (haldane_diff_linear eta2 v1 v3)
    rw [Int.sub_add_cancel] at ha
    rw [Int.add_comm (eta2 * (v3 - v1)) v1] at ha
    exact ha
  rw [h1, h2]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right he (Int.sub_nonneg.mpr hv)) v1

theorem reg_loss_ge_ce {lce ha wSq : Int} (h1 : 0 <= ha) (h2 : 0 <= wSq) :
    lce <= regLoss lce ha wSq := by
  unfold regLoss
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg h1 h2)

theorem reg_loss_zero_alpha (lce wSq : Int) : regLoss lce 0 wSq = lce := by
  unfold regLoss
  rw [Int.zero_mul wSq, Int.add_zero]

theorem weight_frobenius_sq_nonneg (w : Int) : 0 <= w * w := sq_nonneg w

theorem relu_gate_nonneg (x : Int) : 0 <= max 0 x := Int.le_max_left 0 x

theorem relu_gate_monotone {x y : Int} (h : x <= y) : max 0 x <= max 0 y :=
  Int.max_le.mpr ⟨Int.le_max_left 0 y, Int.le_trans h (Int.le_max_right 0 y)⟩

theorem zero_cell_count_nonneg {cnt : Int} (h : 0 <= cnt) : 0 <= cnt + 0 := by
  rw [Int.add_zero]
  exact h

theorem cell_hist_shift (c1 c2 s : Int) : cellHistNorm (c1 + s) (c2 + s) = cellHistNorm c1 c2 := by
  unfold cellHistNorm
  have ha : (c1 + s) - (c2 + s) = (c1 + s) + -(c2 + s) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 s (-c2 + -s)]
  rw [Int.add_comm (-c2) (-s), ← Int.add_assoc s (-s) (-c2), Int.add_right_neg, Int.zero_add]

theorem projective_diff_nonzero {z ze : Int} (h : ze < z) : 0 < z - ze :=
  Int.sub_pos.mpr h

theorem laughing_fill_nu_gap {n1 n2 : Int} (h : n1 <= n2) : 0 <= n2 - n1 :=
  Int.sub_nonneg.mpr h

theorem torus_disk_count_split (d t tot : Int) (h : d + t = tot) (ht : 0 <= t) :
    d <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right ht

theorem mlp_layer_pos {l : Int} (hl : 1 <= l) : 0 < l :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl

theorem cross_entropy_weight_add (w1 w2 : Int) : w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem pfaffian_transition_slack {eta c : Int} (h : eta <= c) : 0 <= c - eta :=
  Int.sub_nonneg.mpr h

theorem polynomial_deg_k_monotone {k1 k2 c : Int} (hk : k1 <= k2) (hc : 0 <= c) :
    k1 * c <= k2 * c := Int.mul_le_mul_of_nonneg_right hk hc

theorem electron_zero_symm (z : Int) : (-z) * (-z) = z * z := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem fqh_transition_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end FqhZeroClusteringCrossEntropy
