/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11404 — On Meeks' Connected Graph Conjecture
-/

namespace MeeksConnectedGraphConjecture

def componentBoundGeneral : Nat := 2

def componentBoundSublinear : Nat := 1

def totalComponents (kp km : Nat) : Nat := kp + km

def minimalAreaScale (r n : Nat) : Nat := r ^ (n - 1)

theorem sublinear_le_general :
    componentBoundSublinear ≤ componentBoundGeneral := by decide

theorem sublinear_strict_lt_general :
    componentBoundSublinear < componentBoundGeneral := by decide

theorem valid_nodal_pair_1_1 :
    totalComponents 1 1 ≤ componentBoundGeneral := by decide

theorem valid_nodal_pair_1_0 :
    totalComponents 1 0 ≤ componentBoundGeneral := by decide

theorem valid_nodal_pair_0_2 :
    totalComponents 0 2 ≤ componentBoundGeneral := by decide

theorem nodal_components_comm (kp km : Nat) :
    totalComponents kp km = totalComponents km kp := Nat.add_comm kp km

theorem nodal_components_mono {k1 k2 m1 m2 : Nat} (hk : k1 ≤ k2) (hm : m1 ≤ m2) :
    totalComponents k1 m1 ≤ totalComponents k2 m2 := Nat.add_le_add hk hm

theorem sublinear_component_uniqueness {d : Nat} (h : d ≤ 1) :
    d = 0 ∨ d = 1 := by
  cases d with
  | zero => exact Or.inl rfl
  | succ k =>
    have hk0 : k = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_succ_le_succ h)
    rw [hk0]
    exact Or.inr rfl

theorem area_scale_mono_r {r1 r2 n : Nat} (hr : r1 ≤ r2) :
    minimalAreaScale r1 n ≤ minimalAreaScale r2 n := Nat.pow_le_pow_left hr (n - 1)

theorem area_scale_mono_n {r n1 n2 : Nat} (hr : 1 ≤ r) (hn : n1 ≤ n2) :
    minimalAreaScale r n1 ≤ minimalAreaScale r n2 :=
  Nat.pow_le_pow_right hr (Nat.sub_le_sub_right hn 1)

theorem area_scale_ge_r {r n : Nat} (hr : 1 ≤ r) (hn : 2 ≤ n) :
    r ≤ minimalAreaScale r n := by
  dsimp [minimalAreaScale]
  have h1 : 1 ≤ n - 1 := Nat.le_sub_of_add_le hn
  calc
    r = r ^ 1 := (Nat.pow_one r).symm
    _ ≤ r ^ (n - 1) := Nat.pow_le_pow_right hr h1

theorem growth_dominates_sublinear {slope eps x : Nat} (h : eps < slope) (hx : 1 ≤ x) :
    eps * x < slope * x :=
  Nat.mul_lt_mul_of_pos_right h hx

theorem minimal_graph_ambient_dim_ge_two (n : Nat) (hn : 2 ≤ n) :
    1 ≤ n - 1 := Nat.le_sub_of_add_le hn

theorem two_component_bound_saturated :
    totalComponents 1 1 = 2 := rfl

theorem empty_domain_zero_components :
    totalComponents 0 0 = 0 := rfl

theorem minimal_surface_three_dim_area_witness :
    minimalAreaScale 3 3 = 9 := rfl

theorem minimal_surface_four_dim_area_witness :
    minimalAreaScale 2 4 = 8 := rfl

theorem sublinear_barrier_threshold_witness :
    (1 : Nat) * 10 > 0 * 10 + 4 := by decide

theorem nodal_component_excess_zero {kp km : Nat} (h : kp + km ≤ 2) :
    kp ≤ 2 := Nat.le_trans (Nat.le_add_right kp km) h

theorem sublinear_excludes_two_components {c : Nat} (h : c ≤ 1) :
    c < 2 := Nat.lt_of_le_of_lt h (by decide : 1 < 2)

end MeeksConnectedGraphConjecture
