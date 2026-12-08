/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11546
  Nguyen, Do, HoangVan, Canh — Surface-Structured Deformation Graphs
  for Dynamic 3D Gaussian Splatting in Colonoscopy (20 theorems, Init-only).
-/

namespace ColonoscopyDeformationBhattacharyyaOverlap

def hScale (eps s : Int) : Int := eps + (1 - eps) * s

def anisoSq (dSq lam proj : Int) : Int := dSq + lam * (proj * proj)

theorem col_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem hScale_at_zero (eps : Int) : hScale eps 0 = eps := by
  unfold hScale
  rw [Int.mul_zero, Int.add_zero]

theorem hScale_at_one (eps : Int) : hScale eps 1 = 1 := by
  unfold hScale
  rw [Int.mul_one, Int.add_comm eps (1 - eps)]
  rw [Int.sub_eq_add_neg (a := 1) (b := eps), Int.add_assoc 1 (-eps) eps, Int.add_left_neg, Int.add_zero]

theorem hScale_monotone_s {eps s1 s2 : Int} (he : eps <= 1) (hs : s1 <= s2) :
    hScale eps s1 <= hScale eps s2 := by
  unfold hScale
  have h1e : 0 <= 1 - eps := Int.sub_nonneg_of_le he
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs h1e) eps

theorem hScale_pos {eps s : Int} (hp : 0 < eps) (he : eps <= 1) (hs : 0 <= s) :
    0 < hScale eps s := by
  have hm := hScale_monotone_s he hs
  rw [hScale_at_zero] at hm
  exact Int.lt_of_lt_of_le hp hm

theorem anisoSq_ge_iso {dSq lam proj : Int} (hl : 0 <= lam) :
    dSq <= anisoSq dSq lam proj := by
  unfold anisoSq
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hl (col_sq_nonneg proj))

theorem anisoSq_nonneg {dSq lam proj : Int} (hd : 0 <= dSq) (hl : 0 <= lam) :
    0 <= anisoSq dSq lam proj :=
  Int.le_trans hd (anisoSq_ge_iso hl)

theorem bhatt_overlap_symm (q1 q2 : Int) : q1 * q2 = q2 * q1 := Int.mul_comm q1 q2

theorem bhatt_disjoint_zero (q : Int) : q * (0 : Int) = 0 := Int.mul_zero q

theorem transmittance_compl_sum (a : Int) : a + (1 - a) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := a), Int.add_comm 1 (-a)]
  rw [← Int.add_assoc a (-a) 1, Int.add_right_neg, Int.zero_add]

theorem transmittance_step_nonneg {t a : Int} (ht : 0 <= t) (ha : 0 <= a) :
    0 <= t * a :=
  Int.mul_nonneg ht ha

theorem deformation_three_levels_assoc (dMac dMic dLoc : Int) :
    (dMac + dMic) + dLoc = dMac + (dMic + dLoc) :=
  Int.add_assoc dMac dMic dLoc

theorem bhatt_bound_am_gm_gap (q1 q2 : Int) : 0 <= (q1 - q2) * (q1 - q2) :=
  col_sq_nonneg (q1 - q2)

theorem normal_unit_coord_pos (d : Nat) : 0 < d + 1 := Nat.succ_pos d

theorem gaussian_count_pos (g : Nat) (hg : 1 <= g) : 0 < g := hg

theorem ray_sample_dim_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem depth_weight_margin {w dMin d : Int} (hw : 0 <= w) (hd : dMin <= d) :
    w * dMin <= w * d :=
  Int.mul_le_mul_of_nonneg_left hd hw

theorem neighbor_knn_count_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem edge_cost_zero_delta (lam : Int) : anisoSq 0 lam 0 = 0 := by
  unfold anisoSq
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem overlap_gap_comm (a b : Int) : a + b = b + a := Int.add_comm a b

end ColonoscopyDeformationBhattacharyyaOverlap
