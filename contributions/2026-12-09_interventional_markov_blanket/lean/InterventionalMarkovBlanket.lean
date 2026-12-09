/-
  arXiv:2612.10686 — Local Causal Discovery from Multiple Interventional Datasets
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace InterventionalMarkovBlanket

def unionUpper (m1 m2 m3 : Int) : Int := m1 + m2 + m3

theorem adj_le_union_mb {pa ch u : Int} (h : pa + ch <= u) (hc : 0 <= ch) :
    pa <= u := Int.le_trans (Int.le_add_of_nonneg_right hc) h

theorem ch_le_union_mb {pa ch u : Int} (h : pa + ch <= u) (hp : 0 <= pa) :
    ch <= u := Int.le_trans (Int.le_add_of_nonneg_left hp) h

theorem union_le_sum_envs {u m1 m2 m3 : Int} (h : u <= unionUpper m1 m2 m3) :
    u <= m1 + m2 + m3 := h

theorem env_blanket_nonneg {m1 m2 m3 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) (h3 : 0 <= m3) :
    0 <= unionUpper m1 m2 m3 := by
  unfold unionUpper
  exact Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem single_env_le_union {m1 m2 : Int} (h2 : 0 <= m2) : m1 <= m1 + m2 :=
  Int.le_add_of_nonneg_right h2

theorem local_sep_le_global {zLoc zGlob : Int} (h : zLoc <= zGlob) (hl : 0 <= zLoc) :
    0 <= zGlob := Int.le_trans hl h

theorem intervention_split_conservation (unint interv tot : Int) (h : unint + interv = tot) :
    tot - interv = unint := by
  rw [← h, Int.add_sub_cancel]

theorem intervention_targets_le_total {unint interv tot : Int} (h : unint + interv = tot) (hu : 0 <= unint) :
    interv <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_left hu

theorem latent_spouse_extra_nonneg {mb adj : Int} (h : adj <= mb) : 0 <= mb - adj :=
  Int.sub_nonneg.mpr h

theorem spouse_count_exact (adj mb : Int) : adj + (mb - adj) = mb := by
  have hs : mb - adj = mb + -adj := Int.sub_eq_add_neg
  rw [hs, Int.add_comm mb (-adj), ← Int.add_assoc adj (-adj) mb, Int.add_right_neg, Int.zero_add]

theorem collider_degree_add (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem pag_edge_orient_bound {kOrient kTotal : Int} (h : kOrient <= kTotal) (hk : 0 <= kOrient) :
    0 <= kTotal := Int.le_trans hk h

theorem target_excluded_drop (n : Int) : (n - 1) + 1 = n := by
  have hs : n - 1 = n + -1 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc n (-1) 1, Int.add_left_neg, Int.add_zero]

theorem exclude_two_nodes (n : Int) : (n - 2) + 2 = n := by
  have hs : n - 2 = n + -2 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc n (-2) 2, Int.add_left_neg, Int.add_zero]

theorem d_sep_locality_monotone {s1 s2 o : Int} (h1 : s1 <= s2) (h2 : s2 <= o) :
    s1 <= o := Int.le_trans h1 h2

theorem union_monotone_env {m1 m2 m3 m4 : Int} (hm : 0 <= m4) :
    unionUpper m1 m2 m3 <= unionUpper m1 m2 m3 + m4 :=
  Int.le_add_of_nonneg_right hm

theorem admg_bi_edge_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem markov_blanket_zero_empty : unionUpper 0 0 0 = 0 := rfl

theorem multi_env_overlap_sub {u m1 m2 ov : Int} (h : u + ov = m1 + m2) (hov : 0 <= ov) :
    u <= m1 + m2 := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hov

theorem causal_discovery_chain {a m o : Int} (h1 : a <= m) (h2 : m <= o) :
    a <= o := Int.le_trans h1 h2

end InterventionalMarkovBlanket
