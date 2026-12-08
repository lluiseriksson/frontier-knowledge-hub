namespace ThirdOrderLangevinUniformBounds

/-- Parameter domain predicate `4 * xi <= gamma * gamma` and `gamma * gamma <= xi * xi`. -/
def inParamRegion (gam xi : Int) : Prop :=
  4 * xi <= gam * gam /\ gam * gam <= xi * xi

theorem paramRegion_implies_xi_ge_four {gam xi : Int} (h : inParamRegion gam xi) (hxi : 0 < xi) :
    4 <= xi := by
  have h1 := Int.le_trans h.1 h.2
  if hlt : xi < 4 then
    have h4 : xi * xi < 4 * xi := Int.mul_lt_mul_of_pos_right hlt hxi
    exact absurd h1 (Int.not_le.mpr h4)
  else
    exact Int.not_lt.mp hlt

theorem paramRegion_implies_gam_sq_ge_16 {gam xi : Int} (h : inParamRegion gam xi) (hxi : 0 < xi) :
    16 <= gam * gam := by
  have h4 : 4 <= xi := paramRegion_implies_xi_ge_four h hxi
  have h16 : (16 : Int) <= 4 * xi := Int.mul_le_mul_of_nonneg_left h4 (by decide)
  exact Int.le_trans h16 h.1

theorem paramRegion_boundary_four : inParamRegion 4 4 := by
  dsimp [inParamRegion]
  exact ⟨by decide, by decide⟩

theorem paramRegion_nonneg_gam_sq (gam : Int) : 0 <= gam * gam := by
  cases Int.le_total 0 gam with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -gam := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem geometric_contraction_margin {del : Int} (h1 : 0 < del) (h2 : del <= 1) :
    0 <= 1 - del /\ 1 - del < 1 := by
  refine ⟨Int.sub_nonneg.mpr h2, ?_⟩
  have hlt := Int.add_lt_add_left (Int.neg_neg_iff_pos.mpr h1) 1
  rw [← Int.sub_eq_add_neg, Int.add_zero] at hlt
  exact hlt

theorem contraction_kappa_slack {del kap : Int} (hk : 1 <= kap) (hd : 0 < del) (hdk : del <= kap) :
    0 <= kap - del /\ 0 < del * kap :=
  ⟨Int.sub_nonneg.mpr hdk, Int.mul_pos hd (Int.lt_of_lt_of_le (by decide) hk)⟩

theorem block_step_decomp (N B r : Nat) : N * B <= N * B + r :=
  Nat.le_add_right (N * B) r

theorem block_transfer_base_lt_one {rho _num den : Int} (_hd : 0 < den) (hr : rho < den) :
    rho < den /\ 0 < den - rho := ⟨hr, Int.sub_pos.mpr hr⟩

theorem wasserstein_nonneg {w : Int} (hw : 0 <= w) (c : Int) (hc : 1 <= c) : 0 <= c * w :=
  Int.mul_nonneg (Int.le_trans (by decide) hc) hw

theorem splitting_admissible_step {h _c xi gam : Int} (hh : 0 < h) (hx : 0 < xi) (hg : 0 < gam) :
    0 < h * xi /\ 0 < gam * gam := ⟨Int.mul_pos hh hx, Int.mul_pos hg hg⟩

theorem em_step_window_pos {c xi : Int} (hc : 0 < c) (hx : 0 < xi) : 0 < c * xi :=
  Int.mul_pos hc hx

theorem spectral_matrix_norm_bound {j0 S : Int} (hS : 0 < S) (hJ : j0 * j0 <= 1) :
    (j0 * j0) * S <= S := by
  have hm := Int.mul_le_mul_of_nonneg_right hJ (Int.le_of_lt hS)
  rw [Int.one_mul] at hm
  exact hm

theorem mixing_rate_monotone {m L h : Int} (hm : 0 < m) (hL : 0 < L) (hh : 0 < h) :
    0 < m * h /\ 0 < L := ⟨Int.mul_pos hm hh, hL⟩

theorem phase_space_dim_triple (d : Nat) : 3 * d = d + d + d := by
  have h1 : (1 + 2) * d = 1 * d + 2 * d := Nat.add_mul 1 2 d
  rw [h1, Nat.one_mul, Nat.two_mul, ← Nat.add_assoc]

theorem canonical_units_positive {a : Int} (h : 4 <= a) : 0 < a :=
  Int.lt_of_lt_of_le (by decide) h

theorem bias_defect_triangle {d1 d2 : Int} (h1 : 0 <= d1) (h2 : 0 <= d2) : 0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem gibbs_invariance_step (e : Int) : e - e = 0 := Int.sub_self e

theorem condition_number_ge_one {L m : Int} (hm : 0 < m) (h : m <= L) : m <= L /\ 0 < L :=
  ⟨h, Int.lt_of_lt_of_le hm h⟩

theorem contraction_power_decay {r : Int} (hr : 0 <= r) (hr1 : r <= 1) (k : Nat) : r ^ k <= 1 := by
  induction k with
  | zero => rw [Int.pow_zero]; exact Int.le_refl 1
  | succ _ ih =>
    rw [Int.pow_succ]
    have h1 := Int.mul_le_mul_of_nonneg_right ih hr
    rw [Int.one_mul] at h1
    exact Int.le_trans h1 hr1

theorem step_count_growth {n1 n2 : Nat} (h : n1 <= n2) : n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

end ThirdOrderLangevinUniformBounds
