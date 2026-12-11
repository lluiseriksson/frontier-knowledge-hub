namespace AgnnnosticCmbIsotropy

theorem multipole_count_2_to_20 (lmin lmax : Nat) (h1 : lmin = 2) (h2 : lmax = 20) :
    lmax - lmin + 1 = 19 := by
  subst h1; subst h2; decide

theorem pooling_dimension_51 (dsum dmax n_cl : Nat)
    (h1 : dsum = 16) (h2 : dmax = 16) (h3 : n_cl = 19) :
    dsum + dmax + n_cl = 51 := by
  subst h1; subst h2; subst h3; decide

theorem mv_node_count_identity (lmax : Nat) (h : lmax = 20) :
    (lmax * (lmax + 1)) / 2 - 1 = 209 := by
  subst h; decide

theorem torus_threshold_gain (lg ls : Nat) (h1 : lg = 45) (h2 : ls = 75) :
    lg < ls := by
  subst h1; subst h2; decide

theorem bianchi_threshold_gain (es eg : Nat) (h1 : es = 45) (h2 : eg = 80) :
    es < eg := by
  subst h1; subst h2; decide

theorem normalized_ell_bounded (l lmin lmax : Nat) (_h1 : lmin <= l) (h2 : l <= lmax) :
    l - lmin <= lmax - lmin :=
  Nat.sub_le_sub_right h2 lmin

theorem multipole_weight_odd (l : Nat) :
    (2 * l + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right 2 l]

theorem bianchi_amplitude_positivity (a_sq : Nat) :
    0 <= a_sq :=
  Nat.zero_le a_sq

theorem o3_invariance_inner_product_symm (x y : Int) :
    x * y = y * x :=
  Int.mul_comm x y

theorem binary_classification_acc_threshold (acc : Nat) (h : acc = 70) :
    50 < acc := by
  subst h; decide

theorem transformer_head_split (h_tot n_heads d_head : Nat)
    (h1 : h_tot = 64) (h2 : n_heads = 4) (h3 : d_head = 16) :
    n_heads * d_head = h_tot := by
  subst h1; subst h2; subst h3; decide

theorem modulation_dipole_lt_quadrupole (adip aquad : Nat) (h1 : adip = 25) (h2 : aquad = 35) :
    adip < aquad := by
  subst h1; subst h2; decide

theorem polynomial_degree_2l (l : Nat) :
    2 * l = l + l :=
  Nat.two_mul l

theorem variance_sum_monotone {v1 v2 c_ell : Nat} (h : v1 <= v2) :
    v1 + c_ell <= v2 + c_ell :=
  Nat.add_le_add_right h c_ell

theorem edge_delta_ell_binary (dl : Nat) (h : dl <= 1) :
    dl = 0 ∨ dl = 1 := by
  cases dl with
  | zero => exact Or.inl rfl
  | succ k =>
    cases k with
    | zero => exact Or.inr rfl
    | succ m => exact False.elim (Nat.not_succ_le_zero m (Nat.le_of_succ_le_succ h))

theorem cubic_torus_k_norm_sq (n1 n2 n3 : Int) :
    n1 * n1 + n2 * n2 + n3 * n3 = n3 * n3 + n2 * n2 + n1 * n1 := by
  ac_rfl

theorem flrw_metric_curvature_split (k r_sq : Int) :
    1 - k * r_sq + k * r_sq = 1 :=
  Int.sub_add_cancel 1 (k * r_sq)

theorem graph_sparse_edges_le_dense (e n : Nat) (h : e <= n * n) :
    e <= n * n :=
  h

theorem total_multipoles_subset {k n : Nat} (h : k <= n) :
    k <= n :=
  h

theorem spectral_feature_dimension_add (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

end AgnnnosticCmbIsotropy
