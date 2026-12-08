namespace HolomorphicCorrespondenceEscapeRates

/-- Scaled dyadic annulus measure `(j - i) / 2^q` numerator `j - i`. -/
def dyadicAnnulusNum (i j : Nat) : Nat := j - i

/-- Survivor cardinality after removing hole size `h` from space size `N`. -/
def survivorInit (n h : Nat) : Nat := n - h

theorem dyadic_annulus_nonneg (i j : Nat) : 0 <= dyadicAnnulusNum i j :=
  Nat.zero_le (dyadicAnnulusNum i j)

theorem dyadic_annulus_additivity {i m j : Nat} (h1 : i <= m) (h2 : m <= j) :
    dyadicAnnulusNum i m + dyadicAnnulusNum m j = dyadicAnnulusNum i j := by
  dsimp [dyadicAnnulusNum]
  have step1 : (m - i) + i = m := Nat.sub_add_cancel h1
  have step2 : (j - m) + m = j := Nat.sub_add_cancel h2
  have hadd : ((m - i) + (j - m)) + i = (j - i) + i := by
    rw [Nat.add_assoc (m - i) (j - m) i, Nat.add_comm (j - m) i]
    rw [← Nat.add_assoc (m - i) i (j - m), step1, Nat.add_comm m (j - m), step2]
    rw [Nat.sub_add_cancel (Nat.le_trans h1 h2)]
  exact Nat.add_right_cancel hadd

theorem dyadic_annulus_partition_full (q : Nat) :
    dyadicAnnulusNum 0 (2 ^ q) = 2 ^ q := rfl

theorem dyadic_annulus_strict_pos {i j : Nat} (h : i < j) :
    0 < dyadicAnnulusNum i j := by
  dsimp [dyadicAnnulusNum]
  exact Nat.sub_pos_of_lt h

theorem survivorInit_anti_mono {n h1 h2 : Nat} (h : h1 <= h2) :
    survivorInit n h2 <= survivorInit n h1 :=
  Nat.sub_le_sub_left h n

theorem survivor_chain_decreasing {w0 w1 w2 : Nat} (h1 : w2 <= w1) (h2 : w1 <= w0) :
    w2 <= w0 := Nat.le_trans h1 h2

theorem survivor_union_hole_monotone {h1 h2 u : Nat} (h : h1 <= h2) (hu : h2 <= u) :
    h1 <= u := Nat.le_trans h hu

theorem escape_rate_hole_monotone {r1 r2 : Int} (h : r1 <= r2) (h1 : 0 <= r1) :
    0 <= r2 /\ r1 <= r2 := ⟨Int.le_trans h1 h, h⟩

theorem preimage_hole_bound {rH rPre : Int} (h : rH <= rPre) (hr : 0 <= rH) :
    0 <= rPre - rH /\ 0 <= rPre := ⟨Int.sub_nonneg.mpr h, Int.le_trans hr h⟩

theorem julia_annulus_bounds_pos {a r : Int} (h1 : 1 <= r) (h2 : r <= a) :
    1 <= a := Int.le_trans h1 h2

theorem semigroup_degree_two_le {d : Nat} (hd : 2 <= d) : 1 < d :=
  Nat.lt_of_lt_of_le (by decide : 1 < 2) hd

theorem survivor_measure_decay {s0 s1 s2 : Int} (h1 : s1 <= s0) (h2 : s2 <= s1) :
    s2 <= s0 := Int.le_trans h2 h1

theorem dyadic_grid_pos (q : Nat) : 0 < 2 ^ q :=
  Nat.pow_pos (by decide)

theorem dyadic_grid_doubling (q : Nat) : 2 ^ (q + 1) = 2 * 2 ^ q := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem complement_size_identity {n h : Nat} (hle : h <= n) : survivorInit n h + h = n := by
  dsimp [survivorInit]
  exact Nat.sub_add_cancel hle

theorem complement_symmetric_split {n h1 h2 : Nat} (h : h1 + h2 = n) :
    survivorInit n h1 = h2 := by
  dsimp [survivorInit]
  rw [← h, Nat.add_comm h1 h2, Nat.add_sub_cancel]

theorem hole_preimage_chain_depth (m : Nat) : m <= m + 1 := Nat.le_succ m

theorem survival_exponent_nonneg (oneMinusP : Int) (hp : 0 <= oneMinusP) (n : Nat) :
    0 <= oneMinusP ^ n := by
  induction n with
  | zero => rw [Int.pow_zero]; decide
  | succ _ ih => rw [Int.pow_succ]; exact Int.mul_nonneg ih hp

theorem escape_power_anti_mono {p1 p2 : Int} (hp : 0 <= p1) (h12 : p1 <= p2) (n : Nat) :
    p1 ^ n <= p2 ^ n := by
  induction n with
  | zero => rw [Int.pow_zero, Int.pow_zero]; exact Int.le_refl 1
  | succ k ih =>
    rw [Int.pow_succ, Int.pow_succ]
    have hp2 : 0 <= p2 := Int.le_trans hp h12
    have hpn : 0 <= p1 ^ k := survival_exponent_nonneg p1 hp k
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h12 hpn) (Int.mul_le_mul_of_nonneg_right ih hp2)

theorem finite_state_correspondence_branch (k : Nat) (hk : 1 <= k) : 0 < k := hk

end HolomorphicCorrespondenceEscapeRates
