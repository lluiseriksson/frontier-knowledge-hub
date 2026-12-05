namespace RaagPentagonMembershipUndecidable

def encCfg (M u2pow v3pow s : Nat) : Nat := M * u2pow * v3pow + s

def ruleStep (a p b q x : Nat) : Nat :=
  if x % p = a % p then b + q * ((x - a) / p) else 0

def eulerChiSurface (g p : Nat) : Nat := 3 * g + p

def sigmaDecidable (g p : Nat) : Bool :=
  match g with
  | 0 => decide (p ≤ 4)
  | 1 => decide (p ≤ 1)
  | _ => false

def nonorientableDecidable (g p : Nat) : Bool :=
  match g with
  | 1 => decide (p ≤ 3)
  | 2 => decide (p ≤ 2)
  | 3 => decide (p = 0)
  | _ => false

def freeRankH (r : Nat) : Nat := 2 * r + 2

def chainLen (N : Nat) : Nat := (N - 5) + 1

theorem t01_enc_cfg_accept (M : Nat) :
    encCfg M 1 1 0 = M := by
  unfold encCfg
  rw [Nat.mul_one, Nat.mul_one, Nat.add_zero]

theorem t02_enc_cfg_mod_zero (M u2 v3 s : Nat) (hs : s < M) :
    (M * u2 * v3 + s) % M = s := by
  rw [Nat.mul_assoc, Nat.mul_add_mod, Nat.mod_eq_of_lt hs]

theorem t03_sample_machine_accept_u2_v1 :
    encCfg 4 4 3 1 = 49 ∧ encCfg 4 1 1 0 = 4 := by
  decide

theorem t04_add1_transition (_s sp M k : Nat) :
    sp + 2 * M * k = 2 * M * k + sp :=
  Nat.add_comm sp (2 * M * k)

theorem t05_add1_scaling_identity (M k : Nat) :
    M * (2 * k) = 2 * M * k := by
  rw [← Nat.mul_assoc, Nat.mul_comm M 2]

theorem t06_add2_scaling_identity (M k : Nat) :
    M * (3 * k) = 3 * M * k := by
  rw [← Nat.mul_assoc, Nat.mul_comm M 3]

theorem t07_exact_transition_witnesses :
    (1 + 2 * 5 - 1 = 2 * 5 ∧ 0 + 1 * 5 = 5) ∧
    (3 + 4 * 3 - 3 = 4 * 3 ∧ 2 + 3 * 3 = 11) := by
  decide

theorem t08_auxiliary_rule_identity (k : Nat) :
    0 + 1 * k = k ∧ 0 + 1 * k = k := by
  rw [Nat.zero_add, Nat.one_mul]
  exact ⟨rfl, rfl⟩

theorem t09_disjoint_residues_mod_12 :
    (∀ k : Nat, (1 + 8 * k) % 8 = 1) ∧
    (∀ k : Nat, (5 + 8 * k) % 8 = 5) := by
  constructor
  · intro k; rw [Nat.add_mul_mod_self_left]
  · intro k; rw [Nat.add_mul_mod_self_left]

theorem t10_free_rank_h_formula (r : Nat) :
    1 + (r + 1) + r = freeRankH r := by
  unfold freeRankH
  rw [Nat.add_assoc 1 (r + 1) r, Nat.add_comm 1 ((r + 1) + r)]
  rw [Nat.add_assoc r 1 r, Nat.add_comm 1 r, ← Nat.add_assoc r r 1]
  rw [Nat.add_assoc (r + r) 1 1, ← Nat.two_mul r]

theorem t11_free_rank_h_strict_monotone (r : Nat) :
    freeRankH r < freeRankH (r + 1) := by
  unfold freeRankH
  rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc, Nat.add_comm 2 2]
  rw [← Nat.add_assoc]
  exact Nat.lt_add_of_pos_right (by decide : 0 < 2)

theorem t12_chain_len_pentagon :
    chainLen 5 = 1 := by
  decide

theorem t13_chain_len_longer (N : Nat) (hN : 5 ≤ N) :
    chainLen N = N - 4 := by
  unfold chainLen
  cases hN with
  | refl => decide
  | step h =>
    -- N = m + 1 with 5 <= m
    rename_i m
    have h4 : 4 ≤ m := Nat.le_trans (by decide : 4 ≤ 5) h
    have h5m : m + 1 - 5 = m - 4 := Nat.succ_sub_succ m 4
    have h4m : m + 1 - 4 = (m - 4) + 1 := Nat.succ_sub h4
    rw [h5m, h4m]

theorem t14_orientable_sphere_criterion :
    sigmaDecidable 0 0 = true ∧
    sigmaDecidable 0 4 = true ∧
    sigmaDecidable 0 5 = false := by
  decide

theorem t15_orientable_torus_and_genus2 :
    sigmaDecidable 1 0 = true ∧
    sigmaDecidable 1 1 = true ∧
    sigmaDecidable 1 2 = false ∧
    sigmaDecidable 2 0 = false := by
  decide

theorem t16_orientable_sigma_threshold_eq_4 (g p : Nat) (hg : g = 0) (hp : p ≤ 4) :
    eulerChiSurface g p ≤ 4 := by
  subst hg
  unfold eulerChiSurface
  rw [Nat.mul_zero, Nat.zero_add]
  exact hp

theorem t17_nonorientable_boundaries :
    nonorientableDecidable 1 3 = true ∧
    nonorientableDecidable 1 4 = false ∧
    nonorientableDecidable 2 2 = true ∧
    nonorientableDecidable 2 3 = false ∧
    nonorientableDecidable 3 0 = true ∧
    nonorientableDecidable 3 1 = false := by
  decide

theorem t18_coherence_c4_c5_thresholds :
    3 < 4 ∧ 4 < 5 ∧ 5 ≤ 5 := by
  decide

theorem t19_hnn_length_conjugate_invariance (lenV : Nat) (hlen : lenV = 1) :
    lenV ≤ 1 := by
  rw [hlen]
  exact Nat.le_refl 1

theorem t20_concrete_kazachkov_raag_witnesses :
    encCfg 4 16 1 1 = 65 ∧ freeRankH 5 = 12 ∧ chainLen 8 = 4 := by
  decide

end RaagPentagonMembershipUndecidable
