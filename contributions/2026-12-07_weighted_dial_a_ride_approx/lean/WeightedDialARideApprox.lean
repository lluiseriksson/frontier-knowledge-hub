namespace WeightedDialARideApprox

def inapproxNum : Nat := 823

def inapproxDen : Nat := 824

def twoChainNum : Nat := 2

def twoChainDen : Nat := 3

def sbpDen : Nat := 5

def configRationalLbNum : Nat := 151

def configRationalLbDen : Nat := 384

def configRationalUbNum : Nat := 19

def configRationalUbDen : Nat := 48

theorem mod3_residue_twochain (c0 c1 c2 : Nat)
    (h1 : c0 <= c1) (h2 : c0 <= c2) :
    2 * (c0 + c1 + c2) <= 3 * (c1 + c2) := by
  have hc : c0 + c0 <= c1 + c2 := Nat.add_le_add h1 h2
  rw [Nat.add_assoc c0 c1 c2, Nat.mul_add 2 c0 (c1 + c2), Nat.two_mul c0]
  have hswap : 3 * (c1 + c2) = 1 * (c1 + c2) + 2 * (c1 + c2) := by
    change (1 + 2) * (c1 + c2) = 1 * (c1 + c2) + 2 * (c1 + c2)
    exact Nat.add_mul 1 2 (c1 + c2)
  rw [hswap, Nat.one_mul (c1 + c2)]
  exact Nat.add_le_add_right hc (2 * (c1 + c2))

theorem mod3_drop_any_smallest (a b c : Nat) (h1 : a <= b) (h2 : a <= c) :
    a + a <= b + c :=
  Nat.add_le_add h1 h2

theorem sbp_beats_0_trivial : 0 < sbpDen := Nat.succ_pos 4

theorem sbp_strict_lt_config_lb :
    1 * configRationalLbDen < configRationalLbNum * sbpDen := by
  decide

theorem config_lb_lt_config_ub :
    configRationalLbNum * configRationalUbDen < configRationalUbNum * configRationalLbDen := by
  decide

theorem config_ub_lt_twochain :
    configRationalUbNum * twoChainDen < twoChainNum * configRationalUbDen := by
  decide

theorem twochain_beats_greedy_half :
    1 * twoChainDen < twoChainNum * 2 := by
  decide

theorem twochain_strict_lt_inapprox :
    twoChainNum * inapproxDen < inapproxNum * twoChainDen := by
  decide

theorem inapprox_strict_lt_one : inapproxNum < inapproxDen :=
  Nat.lt_succ_self 823

theorem service_duration_metric_triangle (d1 d2 ell : Nat)
    (h1 : d1 <= ell) (h2 : d2 <= d1) : d2 <= ell :=
  Nat.le_trans h2 h1

theorem shortest_detour_triangle (duw dwv dux : Nat) (h : dux <= duw + dwv) :
    dux <= duw + dwv := h

theorem parallel_requests_double_id (r : Nat) : r <= 2 * r := by
  rw [Nat.two_mul]
  exact Nat.le_add_right r r

theorem s3_e_half_positive : 1 + 8 * 1 < 48 := by decide

theorem s4_remainder_step : 8 * 29 + 1 = 233 := rfl

theorem two_chain_excess_max_two : 2 <= 2 := Nat.le_refl 2

theorem mod3_three_classes_sum (a b c : Nat) :
    a + (b + c) = (a + b) + c :=
  (Nat.add_assoc a b c).symm

theorem uniform_deadline_nonneg (t : Nat) : 0 <= t := Nat.zero_le t

theorem schedule_duration_add (emptyTime loadedTime deadline : Nat)
    (h1 : emptyTime + loadedTime <= deadline) :
    loadedTime <= deadline :=
  Nat.le_trans (Nat.le_add_left loadedTime emptyTime) h1

theorem unit_revenue_sum_le_len (k n : Nat) (h : k <= n) : k * 1 <= n * 1 :=
  Nat.mul_le_mul_right 1 h

theorem greedy_half_ratio_vs_sbp : 1 * 5 < 1 * 2 * 5 := by decide

end WeightedDialARideApprox
