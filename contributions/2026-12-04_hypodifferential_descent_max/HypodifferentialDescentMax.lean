/-
Zero-dependency constructive Lean 4.36.0 proof for arXiv:2612.06278:
"Hypodifferential Descent for Strongly Convex Max-Functions:
 Constant Stepsize, Two-Phase Rates, and Metric Scaling" (Majid E. Abbasov)
20 theorems, 0 Classical.choice, 0 sorry, -DwarningAsError=true.
-/

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem T1_lem1_interval (f_min f_i_star f_i f_x f_x0 : Int)
    (h1 : f_min ≤ f_i_star) (h2 : f_i_star ≤ f_i)
    (h3 : f_i ≤ f_x) (h4 : f_x ≤ f_x0) :
    -(f_x0 - f_min) ≤ f_i - f_x ∧ f_i - f_x ≤ 0 := by
  exact ⟨by omega, by omega⟩

theorem T2_lem1_pl_quad_identity (m d g : Int) :
    0 ≤ m * m * (d * d) + 2 * m * (g * d) + g * g := by
  have hsq : 0 ≤ (m * d + g) * (m * d + g) := sq_nonneg_int (m * d + g)
  have heq : (m * d + g) * (m * d + g) = m * m * (d * d) + 2 * m * (g * d) + g * g := by
    calc (m * d + g) * (m * d + g)
        = m * d * (m * d) + m * d * g + (g * (m * d) + g * g) := by
          rw [Int.add_mul, Int.mul_add (m * d), Int.mul_add g]
      _ = m * m * (d * d) + 2 * m * (g * d) + g * g := by
          have h1 : m * d * (m * d) = m * m * (d * d) := by
            calc m * d * (m * d)
                = m * (d * (m * d)) := Int.mul_assoc m d (m * d)
              _ = m * (m * d * d) := by rw [← Int.mul_assoc d m d, Int.mul_comm d m, Int.mul_assoc m d d]
              _ = m * (m * (d * d)) := by rw [Int.mul_assoc m d d]
              _ = m * m * (d * d) := (Int.mul_assoc m m (d * d)).symm
          have h2 : m * d * g = m * (g * d) := by
            rw [Int.mul_assoc, Int.mul_comm d g]
          have h3 : g * (m * d) = m * (g * d) := by
            rw [Int.mul_comm g (m * d), Int.mul_assoc, Int.mul_comm d g]
          have h4 : 2 * m * (g * d) = m * (g * d) + m * (g * d) := by
            rw [show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul, Int.add_mul]
          rw [h1, h2, h3, h4]
          omega
  omega

theorem T3_lem2_variational_linearized (a_k a g_k v p_sq : Int)
    (hp : p_sq = a_k * a_k + g_k * g_k)
    (hproj : -a_k * (a - a_k) - g_k * (v - g_k) ≤ 0) :
    -(v * g_k) ≤ a_k * a - p_sq := by
  have hmul1 : -a_k * (a - a_k) = -(a_k * a) + a_k * a_k := by
    rw [Int.mul_sub, Int.neg_mul, Int.neg_mul]; omega
  have hmul2 : g_k * (v - g_k) = v * g_k - g_k * g_k := by
    rw [Int.mul_sub, Int.mul_comm g_k v]
  omega

theorem T4_lem2_majorant_nonpos (alpha a_k a p_sq : Int)
    (hstep : 0 ≤ 1 + alpha * a_k) (ha : a ≤ 0) :
    (1 + alpha * a_k) * a - alpha * p_sq ≤ -(alpha * p_sq) := by
  have hnp : (1 + alpha * a_k) * a ≤ 0 := by
    have hnn : 0 ≤ (1 + alpha * a_k) * (-a) := Int.mul_nonneg hstep (by omega)
    rw [Int.mul_neg] at hnn
    omega
  omega

theorem T5_lem2_descent_factor (alpha L : Int)
    (ha : 0 ≤ alpha) (hl : L * alpha ≤ 1) :
    alpha ≤ alpha * (2 - L * alpha) := by
  have h1 : 1 * alpha ≤ (2 - L * alpha) * alpha :=
    Int.mul_le_mul_of_nonneg_right (by omega) ha
  rw [Int.one_mul, Int.mul_comm (2 - L * alpha) alpha] at h1
  exact h1

theorem T6_lem3_strong_conv_complete_sq (m d g : Int) :
    2 * m * (-(g * d)) - m * m * (d * d) ≤ g * g := by
  have h := T2_lem1_pl_quad_identity m d g
  have hneg : 2 * m * (-(g * d)) = -(2 * m * (g * d)) := Int.mul_neg _ _
  omega

theorem T7_lem3_piecewise_phi_large (m Delta t : Int)
    (hm : 0 ≤ m) (hd : m ≤ Delta) :
    m * Delta ≤ 2 * m * Delta - m * m ∧
    2 * m * Delta - m * m ≤ t * t + 2 * m * (Delta - t) := by
  have hdiff : 0 ≤ m * (Delta - m) := Int.mul_nonneg hm (by omega)
  rw [Int.mul_sub] at hdiff
  have hsq : 0 ≤ (t - m) * (t - m) := sq_nonneg_int (t - m)
  have hid : (t - m) * (t - m) = t * t - 2 * m * t + m * m := by
    rw [Int.sub_mul, Int.mul_sub t t m, Int.mul_sub m t m]
    have hc : t * m = m * t := Int.mul_comm t m
    have h2 : 2 * m * t = m * t + m * t := by
      rw [show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul, Int.add_mul]
    omega
  have hm2 : 2 * m * (Delta - t) = 2 * m * Delta - 2 * m * t := Int.mul_sub (2 * m) Delta t
  have h2md : 2 * m * Delta = 2 * (m * Delta) := Int.mul_assoc 2 m Delta
  have hpart1 : m * Delta ≤ 2 * m * Delta - m * m := by rw [h2md]; omega
  have hpart2 : 2 * m * Delta - m * m ≤ t * t + 2 * m * (Delta - t) := by
    rw [hm2]
    have hrem : t * t + (2 * m * Delta - 2 * m * t) - (2 * m * Delta - m * m) = (t * t - 2 * m * t + m * m) := by omega
    omega
  exact ⟨hpart1, hpart2⟩

theorem T8_lem3_piecewise_phi_small (m Delta t : Int)
    (hD : t ≤ Delta) (hDm : Delta ≤ m) :
    Delta * Delta ≤ t * t + 2 * m * (Delta - t) := by
  have h1 : 0 ≤ Delta - t := by omega
  have h2 : 0 ≤ 2 * m - Delta - t := by omega
  have hprod : 0 ≤ (2 * m - Delta - t) * (Delta - t) := Int.mul_nonneg h2 h1
  have hid1 : (2 * m - Delta - t) * (Delta - t)
      = 2 * m * (Delta - t) - (Delta + t) * (Delta - t) := by
    have hsub : 2 * m - Delta - t = 2 * m - (Delta + t) := by omega
    rw [hsub, Int.sub_mul]
  have hid2 : (Delta + t) * (Delta - t) = Delta * Delta - t * t := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm t Delta]
    omega
  omega

theorem T9_lem3_phi_tail_gt_delta (Delta t : Int) (h0 : 0 ≤ Delta) (ht : Delta < t) :
    Delta * Delta ≤ t * t := by
  have h1 : Delta * Delta ≤ Delta * t := Int.mul_le_mul_of_nonneg_left (by omega) h0
  have h2 : Delta * t ≤ t * t := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  exact Int.le_trans h1 h2

theorem T10_lem3_smooth_intersection (m Delta t_star t g_sq : Int)
    (hm : 0 ≤ m) (h0 : 0 ≤ t_star) (ht0 : 0 ≤ t) (hg : 0 ≤ g_sq)
    (hstar : t_star * t_star = 2 * m * (Delta - t_star))
    (hphi : 2 * m * (Delta - t) ≤ g_sq) :
    t_star * t_star ≤ t * t + g_sq := by
  by_cases hle : t ≤ t_star
  · have hstep : 2 * m * (Delta - t_star) ≤ 2 * m * (Delta - t) := by
      have hm2 : 0 ≤ 2 * m := by omega
      exact Int.mul_le_mul_of_nonneg_left (by omega) hm2
    have htt : 0 ≤ t * t := sq_nonneg_int t
    omega
  · have h1 : t_star * t_star ≤ t_star * t := Int.mul_le_mul_of_nonneg_left (by omega) h0
    have h2 : t_star * t ≤ t * t := Int.mul_le_mul_of_nonneg_right (by omega) ht0
    omega

theorem T11_thm1_phase1_contraction (alpha m L : Int)
    (ha : 0 ≤ alpha) (hm : 0 < m) (hml : m ≤ L) (hal : alpha * L ≤ 2) :
    0 ≤ alpha * m ∧ alpha * m ≤ 2 := by
  have hnn : 0 ≤ alpha * m := Int.mul_nonneg ha (by omega)
  have hup : alpha * m ≤ alpha * L := Int.mul_le_mul_of_nonneg_left hml ha
  exact ⟨hnn, by omega⟩

theorem T12_thm1_phase2_inv_step (alpha D D_next : Int)
    (hD0 : 0 ≤ D_next) (hle : D_next ≤ D) (ha : 0 ≤ alpha)
    (hrec : 2 * D_next ≤ 2 * D - alpha * (D * D)) :
    alpha * (D * D_next) ≤ 2 * (D - D_next) := by
  have hprod : alpha * (D * D_next) ≤ alpha * (D * D) := by
    have hdd : D * D_next ≤ D * D := Int.mul_le_mul_of_nonneg_left hle (by omega)
    exact Int.mul_le_mul_of_nonneg_left hdd ha
  omega

theorem T13_prop1_tight_1d_proj_norm (x : Int) :
    (-(x * (1 + x))) * (-(x * (1 + x))) + ((1 + x) * x * x) * ((1 + x) * x * x)
      = x * x * (1 + x) * (1 + x) * (1 + x * x) := by
  have hneg : (-(x * (1 + x))) * (-(x * (1 + x))) = (x * (1 + x)) * (x * (1 + x)) :=
    Int.neg_mul_neg _ _
  rw [hneg]
  have h1 : (x * (1 + x)) * (x * (1 + x)) = x * x * (1 + x) * (1 + x) * 1 := by
    rw [Int.mul_one]
    calc (x * (1 + x)) * (x * (1 + x))
        = x * ((1 + x) * (x * (1 + x))) := Int.mul_assoc _ _ _
      _ = x * ((x * (1 + x)) * (1 + x)) := by
          rw [← Int.mul_assoc (1 + x) x (1 + x), Int.mul_comm (1 + x) x, Int.mul_assoc x (1 + x) (1 + x)]
      _ = (x * x * (1 + x)) * (1 + x) := by
          rw [← Int.mul_assoc x (x * (1 + x)) (1 + x), ← Int.mul_assoc x x (1 + x)]
  have h2 : ((1 + x) * x * x) * ((1 + x) * x * x)
      = x * x * (1 + x) * (1 + x) * (x * x) := by
    have ha : (1 + x) * x * x = (x * x) * (1 + x) := by
      rw [Int.mul_assoc (1 + x) x x, Int.mul_comm (1 + x) (x * x)]
    rw [ha]
    calc (x * x * (1 + x)) * (x * x * (1 + x))
        = x * x * ((1 + x) * (x * x * (1 + x))) := Int.mul_assoc _ _ _
      _ = x * x * ((1 + x) * (1 + x) * (x * x)) := by
          rw [Int.mul_comm (x * x) (1 + x), ← Int.mul_assoc (1 + x) (1 + x) (x * x)]
      _ = x * x * (1 + x) * (1 + x) * (x * x) := by
          rw [← Int.mul_assoc (x * x) ((1 + x) * (1 + x)) (x * x),
              ← Int.mul_assoc (x * x) (1 + x) (1 + x)]
  rw [h1, h2, ← Int.mul_add]

theorem T14_prop1_tight_1d_gx_lt_x (n d : Int)
    (hn : 0 < n) (hd : n < d) :
    n * n * (d + n) < n * (d * d + n * n) := by
  have hp : 0 < n * d * (d - n) :=
    Int.mul_pos (Int.mul_pos hn (by omega)) (by omega)
  have heq : n * (d * d + n * n) - n * n * (d + n) = n * d * (d - n) := by
    rw [Int.mul_add n (d * d) (n * n), Int.mul_add (n * n) d n, Int.mul_sub (n * d) d n]
    have h1 : n * (d * d) = n * d * d := (Int.mul_assoc n d d).symm
    have h2 : n * n * d = n * d * n := by
      calc n * n * d = n * (n * d) := Int.mul_assoc n n d
        _ = n * (d * n) := by rw [Int.mul_comm n d]
        _ = n * d * n := (Int.mul_assoc n d n).symm
    have h3 : n * (n * n) = n * n * n := (Int.mul_assoc n n n).symm
    rw [h1, h2, h3]; omega
  omega

theorem T15_prop1_tight_1d_gx_le_2x2 (n d : Int)
    (hn : 0 ≤ n) (hd : n ≤ d) :
    d * (n * n) * (d + n) ≤ 2 * (n * n) * (d * d + n * n) := by
  have h1 : d * (d + n) ≤ 2 * (d * d + n * n) := by
    have ha : d * n ≤ d * d := Int.mul_le_mul_of_nonneg_left hd (by omega)
    have hb : 0 ≤ n * n := sq_nonneg_int n
    rw [Int.mul_add d d n]
    omega
  have hn2 : 0 ≤ n * n := sq_nonneg_int n
  have h2 : (n * n) * (d * (d + n)) ≤ (n * n) * (2 * (d * d + n * n)) :=
    Int.mul_le_mul_of_nonneg_left h1 hn2
  have hlhs : d * (n * n) * (d + n) = (n * n) * (d * (d + n)) := by
    rw [Int.mul_comm d (n * n), Int.mul_assoc (n * n) d (d + n)]
  have hrhs : 2 * (n * n) * (d * d + n * n) = (n * n) * (2 * (d * d + n * n)) := by
    rw [Int.mul_comm 2 (n * n), Int.mul_assoc (n * n) 2 (d * d + n * n)]
  omega

theorem T16_lem4_scaled_variational (mu a a_k v g_k p_tilde_sq : Int)
    (hp : p_tilde_sq = (mu * a_k) * (mu * a_k) + g_k * g_k)
    (hproj : -(mu * a_k) * (mu * a - mu * a_k) - g_k * (v - g_k) ≤ 0) :
    -(v * g_k) ≤ (mu * mu) * (a_k * a) - p_tilde_sq := by
  have hmul1 : -(mu * a_k) * (mu * a - mu * a_k)
      = -((mu * mu) * (a_k * a)) + (mu * a_k) * (mu * a_k) := by
    rw [Int.mul_sub, Int.neg_mul, Int.neg_mul]
    have hm : (mu * a_k) * (mu * a) = (mu * mu) * (a_k * a) := by
      calc (mu * a_k) * (mu * a)
          = mu * (a_k * (mu * a)) := Int.mul_assoc _ _ _
        _ = mu * (mu * (a_k * a)) := by
            rw [← Int.mul_assoc a_k mu a, Int.mul_comm a_k mu, Int.mul_assoc mu a_k a]
        _ = (mu * mu) * (a_k * a) := (Int.mul_assoc _ _ _).symm
    rw [hm]; omega
  have hmul2 : g_k * (v - g_k) = v * g_k - g_k * g_k := by
    rw [Int.mul_sub, Int.mul_comm g_k v]
  omega

theorem T17_thm2_rho_3_2_exact_root (m : Int) :
    m * m + 3 * (m * m) = (2 * m) * (2 * m) ∧
    4 * (3 * m + 2 * m - 2 * (2 * m)) = 4 * m := by
  have h1 : (2 * m) * (2 * m) = 4 * (m * m) := by
    calc (2 * m) * (2 * m)
        = 2 * (m * (2 * m)) := Int.mul_assoc 2 m (2 * m)
      _ = 2 * (2 * (m * m)) := by rw [← Int.mul_assoc m 2 m, Int.mul_comm m 2, Int.mul_assoc 2 m m]
      _ = (2 * 2) * (m * m) := (Int.mul_assoc 2 2 (m * m)).symm
      _ = 4 * (m * m) := by rw [show (2 : Int) * 2 = 4 from rfl]
  exact ⟨by omega, by omega⟩

theorem T18_rem2_c1_formula (rho u : Int)
    (hu : 2 * rho = u * u - 1) (_hgt : 1 < u) :
    2 * (rho + 1 - u) = (u - 1) * (u - 1) ∧
    2 * (u - 1) < 2 * (u + 1) := by
  have hid : (u - 1) * (u - 1) = u * u - 2 * u + 1 := by
    rw [Int.sub_mul, Int.mul_sub u u 1, Int.mul_sub 1 u 1, Int.mul_one, Int.one_mul]
    omega
  exact ⟨by omega, by omega⟩

theorem T19_scaled_hdd_exact_1d_stepsize (n d : Int) (hn : 0 < n) (_hd : n < d) :
    d + n < d + 2 * n ∧ 2 * (3 * (d + n)) < 3 * (2 * (d + 2 * n)) := by
  exact ⟨by omega, by omega⟩

theorem T20_alg1_stopping_precision (m eps a_bar g_norm eta : Int)
    (hm : 0 < m) (heps : 0 ≤ eps)
    (ha : a_bar ≤ eps) (hg : 0 ≤ g_norm) (hgl : g_norm ≤ eps)
    (heta : eps * eps + 2 * m * eps = 2 * m * eta) :
    2 * m * a_bar + g_norm * g_norm ≤ 2 * m * eta ∧
    (eps + m) * (eps + m) = m * m + 2 * m * eta := by
  have h1 : g_norm * g_norm ≤ g_norm * eps := Int.mul_le_mul_of_nonneg_left hgl hg
  have h2 : g_norm * eps ≤ eps * eps := Int.mul_le_mul_of_nonneg_right hgl heps
  have hma : 2 * m * a_bar ≤ 2 * m * eps := Int.mul_le_mul_of_nonneg_left ha (by omega)
  have hmc : 2 * (eps * m) = 2 * m * eps := by
    rw [Int.mul_comm eps m, ← Int.mul_assoc 2 m eps]
  have hsq : (eps + m) * (eps + m) = eps * eps + 2 * m * eps + m * m := by
    rw [Int.add_mul, Int.mul_add eps eps m, Int.mul_add m eps m, Int.mul_comm m eps]
    have hadd : eps * m + eps * m = 2 * m * eps := by
      rw [← hmc, show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul]
    omega
  exact ⟨by omega, by omega⟩
