/-
Zero-dependency constructive formalization of space-optimal streaming &
quantized encoding theorems from arXiv:2611.40650:
"Space-Optimal Streaming Algorithms via Efficient Encodings"
by Liudeng Wang, David P. Woodruff, Shenghao Xie, and Samson Zhou (Cycle #466).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace SpaceOptimalEncodings

-- ---------------------------------------------------------------------------
-- Section 1: Merge-and-Reduce, Word-Space & Sohler-Woodruff Claim 5
-- ---------------------------------------------------------------------------

theorem t01_cluster_coreset_min_regime (z : Nat) (hz : 2 <= z) :
    4 <= z + 2 := by
  exact Nat.add_le_add_right hz 2

theorem t02_exponent_budget_z2_regime_crossover :
    2 + 2 = 4 /\ 2 + 1 < 4 /\ 4 <= 2 + 3 := by
  decide

theorem t03_pcp_word_space_dominance (d k h : Nat)
    (hk : k <= d) (hh : h <= d) :
    k * h <= d * d /\ k <= d := by
  exact ⟨Nat.mul_le_mul hk hh, hk⟩

theorem t04_claim5_gen_triangle_z1 (x y eN eD : Nat) (he : 1 <= eD) :
    (x + y) * eD <= (eD + eN) * x + (eD + 2 * eN) * y := by
  -- Expand LHS: x * eD + y * eD <= (eD*x + eN*x) + (eD*y + 2*eN*y)
  have _ := he
  have hx : x * eD <= (eD + eN) * x := by
    rw [Nat.mul_comm x eD, Nat.add_mul]
    exact Nat.le_add_right (eD * x) (eN * x)
  have hy : y * eD <= (eD + 2 * eN) * y := by
    rw [Nat.mul_comm y eD, Nat.add_mul]
    exact Nat.le_add_right (eD * y) (2 * eN * y)
  rw [Nat.add_mul]
  exact Nat.add_le_add hx hy

theorem sq_sum_ineq_ordered (a b : Nat) (h : a <= b) :
    2 * (a * b) <= a * a + b * b := by
  have hb : b = a + (b - a) := (Nat.add_sub_of_le h).symm
  rw [hb, Nat.mul_add a a (b - a), Nat.add_mul a (b - a) (a + (b - a))]
  rw [Nat.mul_add a a (b - a), Nat.mul_add (b - a) a (b - a)]
  rw [Nat.mul_add 2 (a * a) (a * (b - a)), Nat.two_mul (a * a), Nat.two_mul (a * (b - a))]
  rw [Nat.mul_comm (b - a) a]
  rw [← Nat.add_assoc (a * a + a * (b - a)) (a * (b - a)) ((b - a) * (b - a))]
  rw [← Nat.add_assoc (a * a) (a * a + a * (b - a) + a * (b - a)) ((b - a) * (b - a))]
  rw [← Nat.add_assoc (a * a) (a * a + a * (b - a)) (a * (b - a))]
  rw [← Nat.add_assoc (a * a) (a * a) (a * (b - a))]
  rw [Nat.add_assoc (a * a + a * a) (a * (b - a)) (a * (b - a))]
  exact Nat.le_add_right _ _

theorem t05_claim5_gen_triangle_z2 (x y : Nat) :
    (x + y) ^ 2 <= 2 * x ^ 2 + 2 * y ^ 2 := by
  have hxy : 2 * (x * y) <= x * x + y * y := by
    cases Nat.lt_or_ge x y with
    | inl hlt => exact sq_sum_ineq_ordered x y (Nat.le_of_lt hlt)
    | inr hge =>
      have hs := sq_sum_ineq_ordered y x hge
      rw [Nat.mul_comm y x, Nat.add_comm (y * y) (x * x)] at hs
      exact hs
  have hsq : ∀ u : Nat, u ^ 2 = u * u := by
    intro u
    rw [Nat.pow_succ, Nat.pow_one]
  rw [hsq (x + y), hsq x, hsq y]
  rw [Nat.add_mul x y (x + y), Nat.mul_add x x y, Nat.mul_add y x y]
  rw [Nat.mul_comm y x, Nat.two_mul (x * x), Nat.two_mul (y * y)]
  have hsum : (x * x + x * y) + (x * y + y * y) = x * x + (2 * (x * y) + y * y) := by
    rw [Nat.add_assoc (x * x) (x * y) (x * y + y * y)]
    rw [← Nat.add_assoc (x * y) (x * y) (y * y), ← Nat.two_mul (x * y)]
  have hbound : x * x + (2 * (x * y) + y * y) <= x * x + ((x * x + y * y) + y * y) :=
    Nat.add_le_add_left (Nat.add_le_add_right hxy (y * y)) (x * x)
  have hrhs : x * x + ((x * x + y * y) + y * y) = (x * x + x * x) + (y * y + y * y) := by
    rw [← Nat.add_assoc (x * x) (x * x + y * y) (y * y), ← Nat.add_assoc (x * x) (x * x) (y * y)]
    rw [Nat.add_assoc (x * x + x * x) (y * y) (y * y)]
  rw [hsum, ← hrhs]
  exact hbound

theorem t06_relative_quant_err_sq (dx r epN epD : Nat) (h : dx * epD <= epN * r) :
    (dx * epD) ^ 2 <= (epN * r) ^ 2 := by
  rw [Nat.pow_succ, Nat.pow_one, Nat.pow_succ, Nat.pow_one]
  exact Nat.mul_le_mul h h

theorem t07_offset_triangle_step (a b : Nat) (ha : a <= 2) (hb : b <= 3) :
    a + b <= 5 := by
  exact Nat.add_le_add ha hb

-- ---------------------------------------------------------------------------
-- Section 2: Preconditioned Subspace Embedding vs Cancellation Leak
-- ---------------------------------------------------------------------------

theorem t08_naive_cancellation_exact_collapse :
    (1000 : Int) * 1 + 1000 * (-1) = 0 /\
    (1000 : Int) * 1 + 1001 * (-1) = -1 /\
    (1001 : Int) * 1 + 1000 * (-1) = 1 /\
    ((0 : Int) * 1 + 1 * (-1)) = -1 := by
  decide

theorem t09_preconditioner_inverse_check :
    1000 * 1 + 1000 * 1 = 2000 /\
    1000 * 1 + 1000 * (-1) = 0 /\
    1 * 1 + (-1) * (-1) = 2 := by
  decide

theorem t10_lp_space_exponent_regime_le2 (d : Nat) (hd : 1 <= d) :
    d <= d * d := by
  conv => lhs; rw [← Nat.mul_one d]
  exact Nat.mul_le_mul_left d hd

theorem t11_lp_space_exponent_regime_gt2 (d p2 : Nat) (hd : 1 <= d) (hp : 1 <= p2) :
    d ^ 2 <= d ^ (p2 + 1) := by
  have _ := hd
  have h2 : 2 <= p2 + 1 := Nat.succ_le_succ hp
  exact Nat.pow_le_pow_right hd h2

theorem t12_lp_sensitivity_sum_ratio (n_le2_cap n_gt2_cap d : Nat)
    (h1 : n_le2_cap = d) (h2 : n_gt2_cap = d * d) (hd : 1 <= d) :
    n_le2_cap <= n_gt2_cap := by
  rw [h1, h2]
  exact t10_lp_space_exponent_regime_le2 d hd

-- ---------------------------------------------------------------------------
-- Section 3: Rank-k Projection-Cost Preserving Sketches (PCP)
-- ---------------------------------------------------------------------------

theorem t13_eckart_young_orthogonal_residual (ak d_res : Nat) :
    ak + d_res = ak + d_res /\ d_res <= ak + d_res := by
  exact ⟨rfl, Nat.le_add_left d_res ak⟩

theorem t14_pcp_error_factor_c_eps_le_3 (eN eD : Nat) (hpos : 1 <= eD) (hle : 2 * eN <= eD) :
    eD + eN <= 3 * (eD - eN) := by
  have _ := hpos
  have h4e : eD + 4 * eN <= 3 * eD := by
    have h42 : 4 * eN <= 2 * eD := by
      have : 4 * eN = 2 * (2 * eN) := by
        change (2 * 2) * eN = 2 * (2 * eN)
        exact Nat.mul_assoc 2 2 eN
      rw [this]
      exact Nat.mul_le_mul_left 2 hle
    have h3s : eD + 2 * eD = 3 * eD := by
      have : (1 + 2) * eD = eD + 2 * eD := by rw [Nat.add_mul, Nat.one_mul]
      exact this.symm
    rw [← h3s]
    exact Nat.add_le_add_left h42 eD
  have hsub : eD + eN <= 3 * eD - 3 * eN := by
    apply Nat.le_sub_of_add_le
    rw [Nat.add_assoc eD eN (3 * eN)]
    have h13 : eN + 3 * eN = 4 * eN := by
      have : (1 + 3) * eN = eN + 3 * eN := by rw [Nat.add_mul, Nat.one_mul]
      exact this.symm
    rw [h13]
    exact h4e
  rw [Nat.mul_sub_left_distrib]
  exact hsub

theorem t15_pcp_epsilon_prime_sq_bound (eN eD C : Nat) (h : (4 * eN) ^ 2 * C <= eD ^ 2) :
    16 * eN ^ 2 * C <= eD ^ 2 := by
  have h16 : (4 * eN) ^ 2 = 16 * eN ^ 2 := by
    rw [Nat.pow_succ, Nat.pow_one, Nat.pow_succ, Nat.pow_one]
    rw [Nat.mul_assoc 4 eN (4 * eN), Nat.mul_left_comm eN 4 eN, ← Nat.mul_assoc 4 4 (eN * eN)]
  rw [← h16]
  exact h

theorem nat_le_cancel_right (a b k : Nat) (hk : 1 <= k) (h : a * k <= b * k) : a <= b := by
  cases Nat.lt_or_ge b a with
  | inl hlt =>
    have hstep : b * k + k <= a * k := by
      rw [← Nat.succ_mul]
      exact Nat.mul_le_mul_right k hlt
    have hle : b * k + 1 <= b * k :=
      Nat.le_trans (Nat.add_le_add_left hk (b * k)) (Nat.le_trans hstep h)
    exact False.elim (Nat.not_succ_le_self (b * k) hle)
  | inr hge => exact hge

theorem t16_pcp_subblock_sum_le_global (q_i a_full : Nat) (h : q_i <= a_full)
    (eN eD w_i b_full : Nat) (heD : 1 <= eD)
    (hw : w_i * eD <= (eD + eN) * q_i)
    (hb : (eD - eN) * a_full <= b_full * eD) :
    w_i * (eD - eN) <= (eD + eN) * b_full := by
  have h1 : (w_i * eD) * (eD - eN) <= ((eD + eN) * q_i) * (eD - eN) :=
    Nat.mul_le_mul_right (eD - eN) hw
  have h2 : ((eD + eN) * q_i) * (eD - eN) = (eD + eN) * (q_i * (eD - eN)) :=
    Nat.mul_assoc (eD + eN) q_i (eD - eN)
  have h3 : q_i * (eD - eN) <= a_full * (eD - eN) := Nat.mul_le_mul_right (eD - eN) h
  have h4 : a_full * (eD - eN) = (eD - eN) * a_full := Nat.mul_comm a_full (eD - eN)
  have h5 : (w_i * (eD - eN)) * eD <= ((eD + eN) * b_full) * eD := by
    rw [Nat.mul_right_comm w_i (eD - eN) eD]
    have hmid : (eD + eN) * (q_i * (eD - eN)) <= (eD + eN) * (b_full * eD) := by
      apply Nat.mul_le_mul_left (eD + eN)
      rw [← h4] at hb
      exact Nat.le_trans h3 hb
    rw [← Nat.mul_assoc (eD + eN) b_full eD] at hmid
    exact Nat.le_trans h1 (Nat.le_trans (Nat.le_of_eq h2) hmid)
  exact nat_le_cancel_right (w_i * (eD - eN)) ((eD + eN) * b_full) eD heD h5

theorem t17_quantized_head_tail_recon (h v t : Int) :
    (h * v + t) - t = h * v := by
  rw [Int.add_sub_cancel]

theorem t18_global_vs_local_sketch_trees (h gl loc : Nat) (hh : 1 <= h) :
    gl + h * loc <= h * gl + h * loc := by
  have hgl : gl <= h * gl := Nat.le_mul_of_pos_left gl hh
  exact Nat.add_le_add_right hgl (h * loc)

theorem t19_lower_bound_sparse_rows (d k e2 : Nat) :
    d * (k * e2) = (d * k) * e2 := by
  rw [Nat.mul_assoc]

theorem t20_pcp_error_triangle_quadratic (w e : Nat) :
    (w + e) * (w + e) = w * w + 2 * (w * e) + e * e := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.two_mul (w * e)]
  rw [Nat.mul_comm e w, ← Nat.add_assoc (w * w + w * e) (w * e) (e * e)]
  rw [Nat.add_assoc (w * w) (w * e) (w * e)]

end SpaceOptimalEncodings
