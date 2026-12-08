namespace BivariateBicycleQldpcCss

/-- Total physical qubit count `2 * ell * m` in bivariate bicycle code. -/
def bbPhysicalQubits (ell m : Nat) : Nat := 2 * (ell * m)

/-- Two-qubit CZ gate count `2 * J * m * w`. -/
def czGateCount (jPar m w : Nat) : Nat := 2 * jPar * m * w

/-- Mod-2 CSS stabilizer overlap `(a * b + b * a) % 2`. -/
def cssOverlapMod2 (a b : Nat) : Nat := (a * b + b * a) % 2

theorem cssOverlapMod2_vanishes (a b : Nat) : cssOverlapMod2 a b = 0 := by
  dsimp [cssOverlapMod2]
  rw [Nat.mul_comm b a, ← Nat.two_mul (a * b)]
  exact Nat.mul_mod_right 2 (a * b)

theorem cssOverlapMod2_comm (a b : Nat) : cssOverlapMod2 a b = cssOverlapMod2 b a := by
  rw [cssOverlapMod2_vanishes a b, cssOverlapMod2_vanishes b a]

theorem bbPhysicalQubits_symm (ell m : Nat) :
    bbPhysicalQubits ell m = bbPhysicalQubits m ell := by
  dsimp [bbPhysicalQubits]
  rw [Nat.mul_comm ell m]

theorem bbPhysicalQubits_pos {ell m : Nat} (hl : 1 <= ell) (hm : 1 <= m) :
    2 <= bbPhysicalQubits ell m := by
  dsimp [bbPhysicalQubits]
  have hlm : 1 <= ell * m := Nat.mul_le_mul hl hm
  exact Nat.mul_le_mul_left 2 hlm

theorem czGateCount_double (jPar m w : Nat) :
    czGateCount jPar m w = 2 * (jPar * m * w) := by
  dsimp [czGateCount]
  rw [Nat.mul_assoc 2 jPar m, Nat.mul_assoc 2 (jPar * m) w]

theorem czGateCount_even (jPar m w : Nat) : czGateCount jPar m w % 2 = 0 := by
  rw [czGateCount_double jPar m w]
  exact Nat.mul_mod_right 2 (jPar * m * w)

theorem czGateCount_monotone_w {jPar m w1 w2 : Nat} (h : w1 <= w2) :
    czGateCount jPar m w1 <= czGateCount jPar m w2 := by
  dsimp [czGateCount]
  exact Nat.mul_le_mul_left (2 * jPar * m) h

theorem logicalQubits_complement {n rkX rkZ : Nat} (h : rkX + rkZ <= n) :
    (n - rkX - rkZ) + (rkX + rkZ) = n := by
  rw [Nat.sub_sub]
  exact Nat.sub_add_cancel h

theorem css_rank_equal_double (rk : Nat) : rk + rk = 2 * rk := (Nat.two_mul rk).symm

theorem rate_complement_bound {jLen ell : Nat} (h : jLen <= ell) :
    jLen + (ell - jLen) = ell := Nat.add_sub_of_le h

theorem high_rate_numerator_nonneg {jLen ell : Nat} (_h : jLen <= ell) :
    0 <= ell - jLen := Nat.zero_le (ell - jLen)

theorem check_weight_sum_comm (wa wb : Nat) : wa + wb = wb + wa := Nat.add_comm wa wb

theorem stabilizer_parity_even_sum (x : Nat) : (x + x) % 2 = 0 := by
  rw [← Nat.two_mul x]
  exact Nat.mul_mod_right 2 x

theorem static_qubit_footprint_pos {n : Nat} (hn : 1 <= n) : 0 < n := hn

theorem syndrome_check_count_le {rk m : Nat} (h : rk <= m) : rk <= m + 1 :=
  Nat.le_trans h (Nat.le_succ m)

theorem cyclic_shift_period_self (ell : Nat) : ell - ell = 0 := Nat.sub_self ell

theorem parity_matrix_col_split (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem logical_k_nonneg (k : Nat) : 0 <= k := Nat.zero_le k

theorem distance_gap_advance (d : Nat) : d < d + 1 := Nat.lt_succ_self d

theorem group_algebra_assoc (a b c : Nat) : a * b * c = a * (b * c) :=
  Nat.mul_assoc a b c

end BivariateBicycleQldpcCss
