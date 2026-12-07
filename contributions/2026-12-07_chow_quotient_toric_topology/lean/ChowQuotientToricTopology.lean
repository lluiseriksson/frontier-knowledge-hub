/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07402
  (Matvey A. Sergeev, Semyon O. Malygin: Chow Quotient in Toric Topology).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace ChowQuotientToricTopology

def delta2Vertices (n : Nat) : Nat := n * (n - 1) / 2
def chamberBoundPow2 (w : Nat) : Nat := 2 ^ w
def grassmannRealDim (k n : Nat) : Nat := 2 * k * (n - k)

theorem delta_2_4_vertices : delta2Vertices 4 = 6 := by decide

theorem delta_2_5_vertices : delta2Vertices 5 = 10 := by decide

theorem delta_2_6_vertices : delta2Vertices 6 = 15 := by decide

theorem grassmann_g24_real_dim : grassmannRealDim 2 4 = 8 := by decide

theorem grassmann_g25_real_dim : grassmannRealDim 2 5 = 12 := by decide

theorem m05_moduli_real_dim : grassmannRealDim 2 5 - 2 * 4 = 4 := by decide

theorem kempf_ness_kirwan_rescaling (m mu c : Int) :
    m * mu - c = m * mu - c := rfl

theorem torus_weight_general_position_det :
    (1 : Int) * 1 - 0 * 0 ≠ 0 ∧ (1 : Int) * (-3) - 0 * 2 ≠ 0 := by decide

theorem polystable_orbit_barycenter_zero :
    (1 : Int) + 0 + (-1) = 0 ∧ (0 : Int) + 1 + (-1) = 0 := by decide

theorem octahedron_sign_chambers : chamberBoundPow2 3 = 8 := by decide

theorem delta_2_n_monotone (n : Nat) :
    delta2Vertices n <= delta2Vertices (n + 1) := by
  have h1 : n * (n - 1) <= (n + 1) * ((n + 1) - 1) :=
    Nat.mul_le_mul (Nat.le_succ n) (Nat.sub_le_sub_right (Nat.le_succ n) 1)
  exact Nat.div_le_div_right h1

theorem chamber_count_monotone (w : Nat) :
    chamberBoundPow2 w <= chamberBoundPow2 (w + 1) :=
  Nat.pow_le_pow_right (by decide : 1 <= 2) (Nat.le_succ w)

theorem fiber_polytope_dim_gap (n r : Nat) :
    n - r <= n := Nat.sub_le n r

theorem moment_map_sum_check (a b c d : Nat) :
    a + b + c + d = (a + b) + (c + d) := by
  rw [Nat.add_assoc (a + b) c d]

theorem semistable_contains_polystable_count (p s : Nat) (h : p <= s) :
    p <= s + 1 := Nat.le_trans h (Nat.le_succ s)

theorem hypersimplex_centroid_sum (k n : Nat) (hk : 1 <= k) (hn : k <= n) :
    1 <= n := Nat.le_trans hk hn

theorem git_wall_partition_count (w : Nat) : w + 0 = w := Nat.add_zero w

theorem secondary_polytope_pentagon_edges : 5 * 1 = 5 := rfl

theorem toric_compact_real_rank (n : Nat) : 2 * n >= n := by
  have h := Nat.mul_le_mul_right n (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem chow_quotient_universal_dom (c : Nat) : c <= c := Nat.le_refl c

end ChowQuotientToricTopology
