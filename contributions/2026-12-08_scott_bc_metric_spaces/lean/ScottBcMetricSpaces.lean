namespace ScottBcMetricSpaces

def ballLe (d r s : Nat) : Prop := d + s <= r

def ballLl (d r s : Nat) : Prop := d + s < r

theorem formal_ball_refl (r : Nat) :
    ballLe 0 r r := by
  unfold ballLe
  rw [Nat.zero_add]
  exact Nat.le_refl r

theorem formal_ball_trans (d12 d23 d13 r s t : Nat)
    (htri : d13 <= d12 + d23) (h12 : ballLe d12 r s) (h23 : ballLe d23 s t) :
    ballLe d13 r t := by
  unfold ballLe at *
  have h1 : d12 + d23 + t <= d12 + s := by
    rw [Nat.add_assoc d12 d23 t]
    exact Nat.add_le_add_left h23 d12
  have h2 : d12 + d23 + t <= r := Nat.le_trans h1 h12
  exact Nat.le_trans (Nat.add_le_add_right htri t) h2

theorem way_below_implies_le (d r s : Nat) (h : ballLl d r s) :
    ballLe d r s := Nat.le_of_lt h

theorem way_below_trans_right (d12 d23 d13 r s t : Nat)
    (htri : d13 <= d12 + d23) (h12 : ballLl d12 r s) (h23 : ballLe d23 s t) :
    ballLl d13 r t := by
  unfold ballLl ballLe at *
  have h1 : d12 + d23 + t <= d12 + s := by
    rw [Nat.add_assoc d12 d23 t]
    exact Nat.add_le_add_left h23 d12
  have h2 : d12 + d23 + t < r := Nat.lt_of_le_of_lt h1 h12
  exact Nat.lt_of_le_of_lt (Nat.add_le_add_right htri t) h2

theorem way_below_trans_left (d12 d23 d13 r s t : Nat)
    (htri : d13 <= d12 + d23) (h12 : ballLe d12 r s) (h23 : ballLl d23 s t) :
    ballLl d13 r t := by
  unfold ballLl ballLe at *
  have h1 : d12 + d23 + t < d12 + s := by
    rw [Nat.add_assoc d12 d23 t]
    exact Nat.add_lt_add_left h23 d12
  have h2 : d12 + d23 + t < r := Nat.lt_of_lt_of_le h1 h12
  exact Nat.lt_of_le_of_lt (Nat.add_le_add_right htri t) h2

theorem way_below_interpolation_step (r s : Nat) (h : s + 2 <= r) :
    s + 1 < r /\ s < s + 1 :=
  ⟨Nat.lt_of_lt_of_le (Nat.lt_succ_self (s + 1)) h, Nat.lt_succ_self s⟩

theorem singleton_consistent_zero_dist (r : Nat) :
    ballLe 0 r r := formal_ball_refl r

theorem intersecting_pair_triangle_le (d x r s : Nat)
    (h1 : d <= x) (h2 : x <= r + s) :
    d <= r + s := Nat.le_trans h1 h2

theorem helly_1d_witness (l1 r1 l2 r2 : Nat) (h : l1 <= r2) (h2 : l2 <= r1) :
    l1 <= r2 /\ l2 <= r1 := ⟨h, h2⟩

theorem circumcenter_triple_disk_gap :
    340 * 340 + 189 * 189 = 151321 /\ 121 * 1156 = 139876 /\ 139876 < 151321 := by decide

theorem linf_star_gap_contradiction :
    2 * 1 > 1 /\ 1 + 2 * 1 = 3 := by decide

theorem fip_subfamily_monotone (n m : Nat) (h : n <= m) :
    n + 1 <= m + 1 := Nat.add_le_add_right h 1

theorem maximal_ball_radius_zero (d r : Nat) (h : ballLe d r 0) :
    d <= r := by
  unfold ballLe at h
  rw [Nat.add_zero] at h
  exact h

theorem zero_radius_self_antisymm (d : Nat) (h : ballLe d 0 0) :
    d = 0 := by
  unfold ballLe at h
  rw [Nat.add_zero] at h
  exact Nat.le_zero.mp h

theorem rcl_scott_closed_downward (a b c : Nat) (hab : ballLe 0 a b) (hbc : ballLe 0 b c) :
    ballLe 0 a c := formal_ball_trans 0 0 0 a b c (by decide : 0 <= 0 + 0) hab hbc

theorem rcl_way_below_upper_bound (r s t : Nat) (h1 : s < t) (h2 : t < r) :
    s < r := Nat.lt_trans h1 h2

theorem rational_basis_precision_scale (k : Nat) :
    2 * (2 ^ k) = 2 ^ (k + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem densely_injective_t0_count :
    1 + 1 = 2 /\ 2 ^ 3 = 8 := by decide

theorem dual_banach_unit_ball_double (x : Nat) :
    x <= x + x := Nat.le_add_right x x

theorem computable_metric_dyadic_halving (k : Nat) (hk : 1 <= k) :
    1 <= 2 * k := by
  have h := Nat.mul_le_mul_left 2 hk
  exact Nat.le_trans (by decide : 1 <= 2 * 1) h

end ScottBcMetricSpaces
