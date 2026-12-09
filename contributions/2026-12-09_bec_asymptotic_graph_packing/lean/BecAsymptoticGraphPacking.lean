/-
  BecAsymptoticGraphPacking (arXiv:2612.10346)
  Zero-dependency Init-only constructive formalization of the
  Bollobas-Eldridge-Catlin product bound, asymptotic degree margin,
  floor splitting identity from eq:few-m, and sparse-set size bounds.
-/

namespace BecAsymptoticGraphPacking

theorem bec_expanded (d1 d2 : Int) :
    (d1 + 1) * (d2 + 1) - 1 = d1 * d2 + d1 + d2 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul]
  have h11 : (1 : Int) * 1 = 1 := rfl
  rw [h11, ← Int.add_assoc (d1 * d2 + d1) d2 1, Int.add_sub_cancel]

theorem bec_iff_expanded (d1 d2 n : Int) :
    (d1 + 1) * (d2 + 1) <= n + 1 ↔ d1 * d2 + d1 + d2 <= n := by
  constructor
  · intro h
    have ha := Int.add_le_add_right h (-1)
    have hl : (d1 + 1) * (d2 + 1) + -1 = d1 * d2 + d1 + d2 := by
      rw [← Int.sub_eq_add_neg, bec_expanded]
    have hr : n + 1 + -1 = n := by
      rw [Int.add_assoc n 1 (-1), Int.add_right_neg, Int.add_zero]
    rw [hl, hr] at ha
    exact ha
  · intro h
    have ha := Int.add_le_add_right h 1
    have hs : (d1 + 1) * (d2 + 1) = (d1 * d2 + d1 + d2) + 1 := by
      have he := bec_expanded d1 d2
      have hb := Int.add_le_add_right (Int.le_of_eq he) 1
      have hc := Int.add_le_add_right (Int.le_of_eq he.symm) 1
      have hsub : (d1 + 1) * (d2 + 1) - 1 + 1 = (d1 + 1) * (d2 + 1) := by
        rw [Int.sub_eq_add_neg, Int.add_assoc ((d1 + 1) * (d2 + 1)) (-1) 1,
            Int.add_left_neg, Int.add_zero]
      rw [hsub] at hb hc
      exact Int.le_antisymm hb hc
    rw [← hs] at ha
    exact ha

theorem product_le_plus_one_product (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    d1 * d2 <= (d1 + 1) * (d2 + 1) := by
  have ha : d1 * d2 <= (d1 + 1) * (d2 + 1) - 1 := by
    rw [bec_expanded, Int.add_assoc (d1 * d2) d1 d2]
    have hs := Int.add_le_add_left (Int.add_nonneg h1 h2) (d1 * d2)
    rw [Int.add_zero] at hs
    exact hs
  have hb : (d1 + 1) * (d2 + 1) - 1 <= (d1 + 1) * (d2 + 1) := by
    have h0 := Int.sub_le_sub_left (by decide : (0 : Int) <= 1) ((d1 + 1) * (d2 + 1))
    rw [Int.sub_zero] at h0
    exact h0
  exact Int.le_trans ha hb

theorem asymptotic_implies_bec (d1 d2 p n : Int)
    (hm : (d1 + 1) * (d2 + 1) <= p) (hp : p <= n + 1) :
    (d1 + 1) * (d2 + 1) <= n + 1 :=
  Int.le_trans hm hp

theorem eps_scaled_le_n (p q n : Int) (hp : 0 <= p) (_hq : p <= q) (hn : 0 <= n) :
    (q - p) * n <= q * n := by
  have hs : q - p <= q := by
    have h0 := Int.sub_le_sub_left hp q
    rw [Int.sub_zero] at h0
    exact h0
  exact Int.mul_le_mul_of_nonneg_right hs hn

theorem eps_scaled_le_bec_bound (p q n : Int) (hp : 0 <= p) (hn : 0 <= n) (hq : 0 <= q) :
    (q - p) * n <= q * (n + 1) := by
  have hs : q - p <= q := by
    have h0 := Int.sub_le_sub_left hp q
    rw [Int.sub_zero] at h0
    exact h0
  have h1 : (q - p) * n <= q * n := Int.mul_le_mul_of_nonneg_right hs hn
  have hn1 : n <= n + 1 := by
    have ha := Int.add_le_add_left (by decide : (0 : Int) <= 1) n
    rw [Int.add_zero] at ha
    exact ha
  have h2 : q * n <= q * (n + 1) := Int.mul_le_mul_of_nonneg_left hn1 hq
  exact Int.le_trans h1 h2

theorem degree_prod_monotone (d1 d1p d2 d2p : Int)
    (h1n : 0 <= d1) (h2n : 0 <= d2) (h1 : d1 <= d1p) (h2 : d2 <= d2p) :
    d1 * d2 <= d1p * d2p :=
  Int.mul_le_mul h1 h2 h2n (Int.le_trans h1n h1)

theorem degree_symm_comm (d1 d2 : Int) :
    (d1 + 1) * (d2 + 1) = (d2 + 1) * (d1 + 1) :=
  Int.mul_comm (d1 + 1) (d2 + 1)

theorem few_m_num_split (d nSz f : Int) :
    (d + 1) * nSz + f + 1 = (d + 1) * nSz + (f + 1) :=
  Int.add_assoc ((d + 1) * nSz) f 1

theorem few_m_ediv_split (d nSz f : Int) (hd : 0 < d + 1) :
    ((d + 1) * nSz + (f + 1)) / (d + 1) = nSz + (f + 1) / (d + 1) := by
  have hne : d + 1 ≠ 0 := Int.ne_of_gt hd
  rw [Int.add_comm ((d + 1) * nSz) (f + 1), Int.mul_comm (d + 1) nSz,
      Int.add_mul_ediv_right (f + 1) nSz hne, Int.add_comm ((f + 1) / (d + 1)) nSz]

theorem few_m_lower_bound (nSz f d : Int) (hf : -1 <= f) (hd : 0 < d + 1) :
    nSz <= nSz + (f + 1) / (d + 1) := by
  have hf1 : 0 <= f + 1 := by
    have ha := Int.add_le_add_right hf 1
    rw [Int.add_left_neg] at ha
    exact ha
  have hq : 0 <= (f + 1) / (d + 1) := Int.ediv_nonneg hf1 (Int.le_of_lt hd)
  have hs := Int.add_le_add_left hq nSz
  rw [Int.add_zero] at hs
  exact hs

theorem few_size_min_bound_1 (nSz f m aSz : Int) (h : nSz + f >= m) :
    min m aSz <= nSz + f :=
  Int.le_trans (Int.min_le_left m aSz) h

theorem few_size_min_bound_2 (nSz f m aSz : Int) (h : nSz + f >= aSz) :
    min m aSz <= nSz + f :=
  Int.le_trans (Int.min_le_right m aSz) h

theorem common_neighbor_den_pos (r : Int) (hr : 0 < r) :
    0 < 2 * r :=
  Int.mul_pos (by decide) hr

theorem sigma2_le_delta_implies_bec (s2 deltaH deltaF n : Int)
    (hs : s2 <= deltaH) (hf : 0 <= deltaF + 1)
    (hbec : (deltaH + 1) * (deltaF + 1) <= n + 1) :
    (s2 + 1) * (deltaF + 1) <= n + 1 := by
  have hs1 : s2 + 1 <= deltaH + 1 := Int.add_le_add_right hs 1
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hs1 hf) hbec

theorem k_bounded_min_degree (d1 d2 capK : Int) (h : d1 <= capK) :
    min d1 d2 <= capK :=
  Int.le_trans (Int.min_le_left d1 d2) h

theorem sparse_pair_density_slack (dS dT eps : Int)
    (h1 : dS - dT < eps) (h2 : -eps < dS - dT) :
    dS - dT < eps ∧ dT - dS < eps := by
  constructor
  · exact h1
  · have hn := Int.neg_lt_neg h2
    rw [Int.neg_neg, Int.neg_sub] at hn
    exact hn

theorem concrete_bec_3_4_25 :
    (3 + 1) * (4 + 1) <= (25 : Int) + 1 := by
  decide

theorem concrete_few_m_sample :
    ((3 + 1) * (5 : Int) + 7 + 1) / (3 + 1) = 5 + (7 + 1) / (3 + 1) := by
  decide

theorem bipartite_vertex_sum (aSz bSz n : Int) (h : aSz + bSz = n) :
    n - aSz = bSz := by
  rw [← h, Int.add_comm aSz bSz, Int.add_sub_cancel]

end BecAsymptoticGraphPacking
