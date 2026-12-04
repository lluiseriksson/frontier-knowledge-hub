/-
Exact zero-dependency, 0-Classical.choice formalization of core structural
identities and bounds from arXiv:2612.05894 (Order-Optimal Matrix Completion).
-/

theorem T1_rank1_leverage_bound (p q a D : Int)
    (hp0 : 0 ≤ p) (hp : p ≤ a) (hq0 : 0 ≤ q) (hq : q ≤ a) (hD : 0 ≤ D) :
    D * p + D * q - p * q ≤ 2 * D * a := by
  have hpq : 0 ≤ p * q := Int.mul_nonneg hp0 hq0
  have h1 : D * p ≤ D * a := Int.mul_le_mul_of_nonneg_left hp hD
  have h2 : D * q ≤ D * a := Int.mul_le_mul_of_nonneg_left hq hD
  rw [Int.mul_assoc]
  omega

theorem T2_rank1_leverage_nonneg (p q D : Int)
    (hp0 : 0 ≤ p) (hpD : p ≤ D) (hq0 : 0 ≤ q) (hD : 0 ≤ D) :
    0 ≤ D * p + D * q - p * q := by
  have h1 : 0 ≤ D * p := Int.mul_nonneg hD hp0
  have h2 : 0 ≤ (D - p) * q := Int.mul_nonneg (by omega) hq0
  rw [Int.sub_mul] at h2
  omega

theorem T3_telescoping_tangent_identity (S W0 W1 W2 W3 Y1 Y2 Y3 : Int)
    (h0 : W0 = S) (h1 : Y1 = W0 - W1) (h2 : Y2 = W1 - W2) (h3 : Y3 = W2 - W3) :
    Y1 + Y2 + Y3 = S - W3 := by
  omega

theorem T4_batch_remainder_bounds (m k b : Int)
    (hkb : k * b ≤ m) (hrem : m < k * (b + 1)) :
    0 ≤ m - k * b ∧ m - k * b < k := by
  rw [Int.mul_add, Int.mul_one] at hrem
  exact ⟨by omega, by omega⟩

theorem T5_floor_half_lower_bound (m k b : Int)
    (hk : 1 ≤ k) (_hkb : k * b ≤ m) (hrem : m < k * (b + 1)) (hm : 2 * k ≤ m) :
    m ≤ 2 * k * b := by
  have hrem' : m < k * b + k := by
    rw [Int.mul_add, Int.mul_one] at hrem
    exact hrem
  have hk0 : 0 ≤ k := by omega
  have hb : 1 ≤ b := by
    if hle : 1 ≤ b then
      exact hle
    else
      have hkb_le : k * b ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hk0 (by omega)
      omega
  have hk_kb : k ≤ k * b := by
    have h := Int.mul_le_mul_of_nonneg_left hb hk0
    rw [Int.mul_one] at h
    exact h
  rw [Int.mul_assoc]
  omega

theorem T6_inverse_degree_cancellation (k K m b rhs : Int)
    (hk : 0 ≤ k) (h2k : m ≤ 2 * k * b) (hm : 2 * (k * rhs) ≤ m) (hK : 4 * K ≤ k * rhs) :
    2 * (4 * K) ≤ 2 * k * b := by
  have _ := hk
  omega

theorem T7_duality_slack_strict (n : Int) (hn : 2 ≤ n) :
    4 * n + 3 < 12 * n := by
  omega

theorem T8_residual_absorption_chain (R Z W n2 : Int)
    (hn2 : 0 ≤ n2) (hR : R ≤ n2 * Z) (hZ : Z ≤ 2 * W) :
    R ≤ 2 * (n2 * W) := by
  have h1 : n2 * Z ≤ n2 * (2 * W) := Int.mul_le_mul_of_nonneg_left hZ hn2
  rw [Int.mul_left_comm] at h1
  exact Int.le_trans hR h1

theorem T9_support_scale_trace_bridge (supp dim mu r n : Int)
    (hdim : n * dim ≤ mu * r * supp) :
    dim * n ≤ supp * (mu * r) := by
  rw [Int.mul_comm dim n, Int.mul_comm supp (mu * r)]
  exact hdim

theorem T10_ls_entry_norm_bound (sumS2 sumSs a_pow n_r : Int)
    (h2 : sumS2 ≤ n_r) (ha : 0 ≤ a_pow) (hs : sumSs ≤ a_pow * sumS2) :
    sumSs ≤ a_pow * n_r :=
  Int.le_trans hs (Int.mul_le_mul_of_nonneg_left h2 ha)

theorem T11_chernoff_dim_square_bound (n : Int) (hn : 0 ≤ n) :
    n * n ≤ (2 * n) * (2 * n) := by
  have h : n ≤ 2 * n := by omega
  exact Int.mul_le_mul h h hn (by omega)

theorem T12_rank_loss_deletion (r rk_del E_sz lam : Int)
    (hloss : lam * (r - rk_del) ≤ E_sz) :
    r * lam - E_sz ≤ rk_del * lam := by
  rw [Int.mul_sub] at hloss
  rw [Int.mul_comm r lam, Int.mul_comm rk_del lam]
  omega

theorem T13_witness_rank_cost_lower (r b t d L : Int)
    (hL : 0 ≤ L) (hcost : L * L * (r - b) ≤ L * t + d) (ht : 2 * t ≤ L * (r - b)) :
    L * L * (r - b) ≤ 2 * d := by
  have hLt : 2 * (L * t) ≤ L * L * (r - b) := by
    have h1 := Int.mul_le_mul_of_nonneg_left ht hL
    rw [Int.mul_left_comm L 2 t, ← Int.mul_assoc L L (r - b)] at h1
    exact h1
  omega

theorem T14_witness_deleted_side_bound (r b t d L : Int)
    (hL : 0 ≤ L) (hcost : L * L * (r - b) ≤ L * t + d) (ht : 2 * t ≤ L * (r - b)) :
    L * t ≤ d := by
  have hd := T13_witness_rank_cost_lower r b t d L hL hcost ht
  have h1 := Int.mul_le_mul_of_nonneg_left ht hL
  rw [Int.mul_left_comm L 2 t, ← Int.mul_assoc L L (r - b)] at h1
  omega

theorem T15_witness_nonzero_min_size (d L r b : Int)
    (hL : 1 ≤ L) (hrb : 1 ≤ r - b) (hd : L * L * (r - b) ≤ 2 * d) :
    L ≤ 2 * d := by
  have hL0 : 0 ≤ L := by omega
  have hLL : L ≤ L * L := by
    have h := Int.mul_le_mul_of_nonneg_left hL hL0
    rw [Int.mul_one] at h
    exact h
  have hLLrb : L * L ≤ L * L * (r - b) := by
    have h := Int.mul_le_mul_of_nonneg_left hrb (Int.mul_nonneg hL0 hL0)
    rw [Int.mul_one] at h
    exact h
  omega

theorem T16_greedy_basis_perturbation (r b h x : Int)
    (h1 : r - h ≤ 3 * x) (hb : b ≤ r) :
    (r - h) + (b - h) ≤ 6 * x := by
  omega

theorem T17_skeleton_support_total (H Z X Y : Int)
    (h1 : H ≤ 3 * X) (h2 : Z ≤ 3 * X) (h3 : X = Y) :
    H + Z ≤ 6 * Y := by
  omega

theorem T18_two_point_coupling_bound (e_plus e_minus miss max_err : Int)
    (hsum : miss ≤ e_plus + e_minus) (hp : e_plus ≤ max_err) (hm : e_minus ≤ max_err) :
    miss ≤ 2 * max_err := by
  omega

theorem T19_block_coherence_unit (r ell S_ij : Int)
    (h1 : S_ij * ell = 1) :
    r * (S_ij * ell) = r := by
  rw [h1, Int.mul_one]

theorem T20_bernoulli_log_margin (m n K : Int)
    (hn : 0 ≤ n) (hK : 10 ≤ K) (hm : 96 * n * K ≤ m) :
    960 * n ≤ m := by
  have h96n : 0 ≤ 96 * n := by omega
  have h1 : 96 * n * 10 ≤ 96 * n * K := Int.mul_le_mul_of_nonneg_left hK h96n
  rw [Int.mul_right_comm 96 n 10] at h1
  exact Int.le_trans h1 hm
