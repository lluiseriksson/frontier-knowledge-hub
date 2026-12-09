/-
  arXiv:2612.10635 — FusedSpaceFed: Enhanced Federated Learning Through Dual-Space Data Fusion
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FedGradientDispersion

def fusedGamma (gOrig bt phi : Int) : Int := gOrig + bt + phi
def dualFusion (x r : Int) : Int := x + r
def dispSq (g gBar : Int) : Int := (g - gBar) * (g - gBar)

private theorem swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
  rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem fused_gamma_diff (gOrig bt phi : Int) :
    fusedGamma gOrig bt phi - gOrig = bt + phi := by
  unfold fusedGamma
  rw [Int.add_assoc gOrig bt phi, Int.add_comm gOrig (bt + phi), Int.add_sub_cancel]

theorem fused_reduction_fwd {gOrig bt phi : Int} (h : bt + phi < 0) :
    fusedGamma gOrig bt phi < gOrig := by
  unfold fusedGamma
  rw [Int.add_assoc gOrig bt phi]
  have ha := Int.add_lt_add_left h gOrig
  rw [Int.add_zero] at ha
  exact ha

theorem fused_reduction_bwd {gOrig bt phi : Int} (h : fusedGamma gOrig bt phi < gOrig) :
    bt + phi < 0 := by
  have hd := Int.sub_pos.mpr h
  have h1 : gOrig - fusedGamma gOrig bt phi = -(bt + phi) := by
    unfold fusedGamma
    rw [Int.add_assoc gOrig bt phi]
    have hs : gOrig - (gOrig + (bt + phi)) = gOrig + -(gOrig + (bt + phi)) := Int.sub_eq_add_neg
    rw [hs, Int.neg_add, ← Int.add_assoc gOrig (-gOrig) (-(bt + phi)), Int.add_right_neg, Int.zero_add]
  rw [h1] at hd
  exact Int.neg_pos.mp hd

theorem fused_gamma_equal_zero (gOrig : Int) : fusedGamma gOrig 0 0 = gOrig := by
  unfold fusedGamma
  rw [Int.add_zero, Int.add_zero]

theorem disp_sq_nonneg (g gBar : Int) : 0 <= dispSq g gBar := sq_nonneg (g - gBar)

theorem disp_sq_zero_mean (g : Int) : dispSq g g = 0 := by
  unfold dispSq
  rw [Int.sub_self g, Int.zero_mul]

theorem disp_variance_identity_two (g1 g2 : Int) :
    (g1 - g2) * (g1 - g2) + (g1 + g2) * (g1 + g2) = 2 * (g1 * g1 + g2 * g2) := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2 (z : Int) : 2 * z = z + z := by rw [h11, Int.add_mul, Int.one_mul]
  have hs (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid, Int.mul_comm v u, ← h2]
  have hd (u v : Int) : (u - v) * (u - v) = (u * u + v * v) + -(2 * (u * v)) := by
    have s1 : u - v = u + -v := Int.sub_eq_add_neg
    have hvv : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [s1, hs u (-v), hvv, Int.mul_neg u v, h2 (-(u * v)), h2 (u * v), Int.neg_add]
  rw [hd g1 g2, hs g1 g2, swap_mid, Int.add_left_neg, Int.add_zero, h2 (g1 * g1 + g2 * g2)]

theorem dual_fusion_zero_residual (x : Int) : dualFusion x 0 = x := Int.add_zero x

theorem dual_fusion_gap (x r1 r2 : Int) (h : r1 <= r2) :
    dualFusion x r1 <= dualFusion x r2 := Int.add_le_add_left h x

theorem client_norm_shift (g1 g2 delta : Int) :
    (g1 + delta) - (g2 + delta) = g1 - g2 := by
  have ha : (g1 + delta) - (g2 + delta) = (g1 + delta) + -(g2 + delta) := Int.sub_eq_add_neg
  have hb : g1 - g2 = g1 + -g2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc g1 delta (-g2 + -delta)]
  rw [Int.add_comm (-g2) (-delta), ← Int.add_assoc delta (-delta) (-g2), Int.add_right_neg, Int.zero_add]

theorem fed_avg_sum_assoc (w1 w2 w3 : Int) : (w1 + w2) + w3 = w1 + (w2 + w3) :=
  Int.add_assoc w1 w2 w3

theorem cohort_size_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem bias_drift_nonneg {b : Int} (hb : 0 <= b) : 0 <= b * b := Int.mul_nonneg hb hb

theorem cross_covariance_bound_step {c u : Int} (h : c <= u) : 0 <= u - c :=
  Int.sub_nonneg.mpr h

theorem lr_decay_monotone {eta g1 g2 : Int} (he : 0 <= eta) (hg : g1 <= g2) :
    eta * g1 <= eta * g2 := Int.mul_le_mul_of_nonneg_left hg he

theorem round_drift_budget {bt phi bound : Int} (h : bt + phi <= bound) (_h0 : 0 <= bound) :
    bt + phi <= bound := Int.le_trans h (Int.le_refl bound)

theorem local_epochs_add (e1 e2 : Int) : e1 + e2 = e2 + e1 := Int.add_comm e1 e2

theorem semantic_code_even (z : Int) : (-z) * (-z) = z * z := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem decoder_recon_err_nonneg (x xHat : Int) : 0 <= (x - xHat) * (x - xHat) :=
  sq_nonneg (x - xHat)

theorem fed_convergence_chain {g1 g2 cap : Int} (h1 : g1 <= g2) (h2 : g2 <= cap) :
    g1 <= cap := Int.le_trans h1 h2

end FedGradientDispersion
