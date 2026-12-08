namespace HeraldedGkpStellarRankActivation

/-- Concentrated-mode Jacobian rank upper bound `N - nj + 1`. -/
def concBound (N nj : Nat) : Nat := N - nj + 1

/-- Symmetric bilinear coordinate count `m * (m + 1) / 2` numerator `m * (m + 1)`. -/
def symModeCoordsTwice (m : Nat) : Nat := m * (m + 1)

theorem concBound_pos {N nj : Nat} (h : nj <= N) : 1 <= concBound N nj := by
  dsimp [concBound]
  have _ := h
  exact Nat.succ_le_succ (Nat.zero_le (N - nj))

theorem concBound_le_total_succ (N nj : Nat) : concBound N nj <= N + 1 := by
  dsimp [concBound]
  exact Nat.succ_le_succ (Nat.sub_le N nj)

theorem concBound_anti_mono {N n1 n2 : Nat} (h : n1 <= n2) :
    concBound N n2 <= concBound N n1 := by
  dsimp [concBound]
  exact Nat.succ_le_succ (Nat.sub_le_sub_left h N)

theorem concBound_at_zero (N : Nat) : concBound N 0 = N + 1 := rfl

theorem concBound_at_all (N : Nat) : concBound N N = 1 := by
  dsimp [concBound]
  rw [Nat.sub_self]

theorem two_mode_coord_count : symModeCoordsTwice 2 = 6 := rfl

theorem two_mode_rank_cap (T : Nat) : Nat.min T 3 <= 3 :=
  Nat.min_le_right T 3

theorem two_mode_rank_le_T (T : Nat) : Nat.min T 3 <= T :=
  Nat.min_le_left T 3

theorem diagonal_active_thresh {n : Nat} (h : 2 <= n) : 1 <= n - 1 := by
  have h1 : 2 - 1 <= n - 1 := Nat.sub_le_sub_right h 1
  exact h1

theorem offdiag_active_both_pos {nj nl : Nat} (hj : 1 <= nj) (hl : 1 <= nl) :
    1 <= nj * nl := Nat.mul_le_mul hj hl

theorem offdiag_symmetric_pair (j l : Nat) : j + l = l + j := Nat.add_comm j l

theorem stellar_parity_even (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem stellar_parity_odd (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right 2 k, Nat.zero_add]

theorem stellar_half_floor_double (N : Nat) : 2 * (N / 2) <= N := by
  have h := Nat.div_add_mod N 2
  have hle : 2 * (N / 2) <= 2 * (N / 2) + N % 2 := Nat.le_add_right _ _
  rw [h] at hle
  exact hle

theorem gkp_fock_cutoff_sum (n1 n2 n3 N : Nat) (h : n1 + n2 + n3 = N) : n1 <= N := by
  have h1 : n1 <= n1 + n2 := Nat.le_add_right n1 n2
  have h2 : n1 + n2 <= n1 + n2 + n3 := Nat.le_add_right (n1 + n2) n3
  rw [← h]
  exact Nat.le_trans h1 h2

theorem rank_monotone_le {r bound : Nat} (h1 : r <= bound) (h2 : bound <= bound + 1) :
    r <= bound + 1 := Nat.le_trans h1 h2

theorem gaussian_unitary_det_preserve (d : Nat) : d * 1 = d := Nat.mul_one d

theorem herald_pattern_nonneg_success (s n : Nat) (_h : s <= n) : 0 <= n - s :=
  Nat.zero_le (n - s)

theorem multi_mode_param_growth (m1 m2 : Nat) (h : m1 <= m2) :
    symModeCoordsTwice m1 <= symModeCoordsTwice m2 := by
  dsimp [symModeCoordsTwice]
  exact Nat.mul_le_mul h (Nat.add_le_add_right h 1)

theorem stellar_rank_add_bounds (r1 r2 : Nat) : r1 <= r1 + r2 /\ r2 <= r1 + r2 :=
  ⟨Nat.le_add_right r1 r2, Nat.le_add_left r2 r1⟩

end HeraldedGkpStellarRankActivation
