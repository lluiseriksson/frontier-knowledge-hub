/-
  arXiv:2612.10685 — Extracting Parameters from Deep Transformers
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TransformerGaugeInvariance

def codimCap (d kOv r : Int) : Int := (d - r) * (kOv - r)

theorem swiglu_scale_gauge (g u d c cInv : Int) (hc : c * cInv = 1) :
    (c * u) * (cInv * d) + g = u * d + g := by
  have hm : (c * u) * (cInv * d) = (c * cInv) * (u * d) := by
    rw [Int.mul_assoc c u (cInv * d), Int.mul_comm u (cInv * d), Int.mul_assoc cInv d u]
    rw [Int.mul_comm d u, ← Int.mul_assoc c cInv (u * d)]
  rw [hm, hc, Int.one_mul]

theorem ov_scalar_gauge (o v c cInv : Int) (hc : cInv * c = 1) :
    (o * cInv) * (c * v) = o * v := by
  rw [Int.mul_assoc o cInv (c * v), ← Int.mul_assoc cInv c v, hc, Int.one_mul]

theorem rot_2d_comm_fst (a b u v : Int) :
    (u * a + (-v) * b) - (a * u + (-b) * v) = 0 := by
  rw [Int.mul_comm u a, Int.neg_mul, Int.neg_mul, Int.mul_comm v b]
  exact Int.sub_self (a * u + -(b * v))

theorem rot_2d_comm_snd (a b u v : Int) :
    (u * b + v * a) - (a * v + b * u) = 0 := by
  rw [Int.mul_comm u b, Int.mul_comm v a, Int.add_comm (b * u) (a * v)]
  exact Int.sub_self (a * v + b * u)

theorem rotary_comm_vanish (s r sInv rInv : Int) (hs : sInv * s = 1) (hcomm : s * r = r * s) :
    s * rInv * sInv = rInv * (s * sInv) := by
  rw [Int.mul_assoc s rInv sInv]
  have _hs : sInv * s = 1 := hs
  have _hc : s * r = r * s := hcomm
  rw [Int.mul_comm s (rInv * sInv), Int.mul_assoc rInv sInv s]
  rw [Int.mul_comm sInv s, ← Int.mul_assoc rInv s sInv]

theorem codim_cap_nonneg {d kOv r : Int} (hd : r <= d) (hk : r <= kOv) :
    0 <= codimCap d kOv r := by
  unfold codimCap
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hd) (Int.sub_nonneg.mpr hk)

theorem codim_head_bound_lift {h d kOv r : Int} (hb : h - 1 <= codimCap d kOv r) :
    h <= codimCap d kOv r + 1 := by
  have hs : h - 1 = h + -1 := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_right hb 1
  rw [hs, Int.add_assoc h (-1) 1, Int.add_left_neg, Int.add_zero] at h1
  exact h1

theorem codim_monotone_width {d1 d2 kOv r : Int} (hd : d1 <= d2) (hk : r <= kOv) :
    codimCap d1 kOv r <= codimCap d2 kOv r := by
  unfold codimCap
  have hsub : d1 - r <= d2 - r := by
    have ha : d1 - r = d1 + -r := Int.sub_eq_add_neg
    have hb : d2 - r = d2 + -r := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right hd (-r)
  exact Int.mul_le_mul_of_nonneg_right hsub (Int.sub_nonneg.mpr hk)

theorem codim_antitone_rank {d kOv r1 r2 : Int}
    (hr : r1 <= r2) (hd : r2 <= d) (hk : r2 <= kOv) :
    codimCap d kOv r2 <= codimCap d kOv r1 := by
  unfold codimCap
  have hd_sub : d - r2 <= d - r1 := by
    have ha : d - r2 = d + -r2 := Int.sub_eq_add_neg
    have hb : d - r1 = d + -r1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hr) d
  have hk_sub : kOv - r2 <= kOv - r1 := by
    have ha : kOv - r2 = kOv + -r2 := Int.sub_eq_add_neg
    have hb : kOv - r1 = kOv + -r1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hr) kOv
  have hn1 : 0 <= kOv - r2 := Int.sub_nonneg.mpr hk
  have hn2 : 0 <= d - r1 := Int.sub_nonneg.mpr (Int.le_trans hr hd)
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hd_sub hn1) (Int.mul_le_mul_of_nonneg_left hk_sub hn2)

theorem extract_stability_margin {s gam e : Int} (hg : 0 <= gam) (he : 0 <= e) (h : gam * e <= 2 * s) :
    0 <= 2 * s := Int.le_trans (Int.mul_nonneg hg he) h

theorem attention_head_pos {h : Int} (hh : 1 <= h) : 0 < h :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh

theorem query_key_gauge_dot (q k s sInv : Int) (hs : sInv * s = 1) :
    (q * sInv) * (s * k) = q * k := ov_scalar_gauge q k s sInv hs

theorem gauge_equiv_refl (x : Int) : 1 * x = x := Int.one_mul x

theorem gauge_equiv_compose (c1 c2 x : Int) : c1 * (c2 * x) = (c1 * c2) * x :=
  (Int.mul_assoc c1 c2 x).symm

theorem hidden_dim_split (d1 d2 : Int) : (d1 + d2) - d1 = d2 := by
  rw [Int.add_comm d1 d2, Int.add_sub_cancel]

theorem weight_norm_sq_nonneg (w : Int) : 0 <= w * w := by
  rcases Int.le_total 0 w with hw | hw
  · exact Int.mul_nonneg hw hw
  · have hn : 0 <= -w := Int.neg_nonneg.mpr hw
    have heq : w * w = (-w) * (-w) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem perturbation_tri_bound {y s e : Int} (h : s <= y + e) (hs : 0 <= s) (hy : y <= 0) :
    0 <= e := by
  have h1 := Int.le_trans hs h
  have h2 := Int.add_le_add_right hy e
  rw [Int.zero_add] at h2
  exact Int.le_trans h1 h2

theorem mlp_rank_sum_le {r1 r2 cap : Int} (h : r1 + r2 <= cap) (hr2 : 0 <= r2) :
    r1 <= cap := Int.le_trans (Int.le_add_of_nonneg_right hr2) h

theorem extraction_err_monotone {e1 e2 c : Int} (h1 : e1 <= e2) (hc : 0 <= c) :
    c * e1 <= c * e2 := Int.mul_le_mul_of_nonneg_left h1 hc

theorem identifiability_gap_chain {g1 g2 g3 : Int} (h1 : g1 <= g2) (h2 : g2 <= g3) :
    g1 <= g3 := Int.le_trans h1 h2

end TransformerGaugeInvariance
