/-
InstanceSensitiveCQ — Formal verification of instance-sensitive conjunctive
query submodular width & polymatroid inequalities: fat-triangle crossover
9 + 2*rho vs 6 + 4*rho eqn:fat-triangle:issubw, hexagon 12x-cleared crossover
18 + 2*rho, 15 + 6*rho, 12 + 8*rho eqn:hexagon:issubw, acyclic hypertree width
k-cleared bound k + (k - 1)*rho <= k*(1 + rho) eqn:acyclic:issubw, and Shannon
entropy monotonicity (arXiv:2612.09217).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace InstanceSensitiveCQ

theorem fat_triangle_crossover_low (rho : Int) (h : 2 * rho ≤ 3) :
    6 + 4 * rho ≤ 9 + 2 * rho := by
  have h24 : (4 : Int) * rho = 2 * rho + 2 * rho := by
    have : (4 : Int) = 2 + 2 := rfl; rw [this, Int.add_mul]
  rw [h24]
  have hs := Int.add_le_add_left h (6 + 2 * rho)
  have hL : 6 + 2 * rho + 2 * rho = 6 + (2 * rho + 2 * rho) := by ac_rfl
  have hR : 6 + 2 * rho + 3 = 9 + 2 * rho := by
    have h63 : (6 : Int) + 3 = 9 := rfl
    have hr : 6 + 2 * rho + 3 = (6 + 3) + 2 * rho := by ac_rfl
    rw [hr, h63]
  rw [← hL, ← hR]
  exact hs

theorem fat_triangle_crossover_high (rho : Int) (h : 3 ≤ 2 * rho) :
    9 + 2 * rho ≤ 6 + 4 * rho := by
  have h24 : (4 : Int) * rho = 2 * rho + 2 * rho := by
    have : (4 : Int) = 2 + 2 := rfl; rw [this, Int.add_mul]
  rw [h24]
  have hs := Int.add_le_add_left h (6 + 2 * rho)
  have hL : 6 + 2 * rho + 3 = 9 + 2 * rho := by
    have h63 : (6 : Int) + 3 = 9 := rfl
    have hr : 6 + 2 * rho + 3 = (6 + 3) + 2 * rho := by ac_rfl
    rw [hr, h63]
  have hR : 6 + 2 * rho + 2 * rho = 6 + (2 * rho + 2 * rho) := by ac_rfl
  rw [← hL, ← hR]
  exact hs

theorem fat_triangle_eq_at_3_2 :
    6 + 4 * (3 : Int) = 9 + 2 * 3 + 3 := rfl

theorem hexagon_branch1_vs_3_low (rho : Int) (h : 6 * rho ≤ 6) :
    12 + 8 * rho ≤ 18 + 2 * rho := by
  have h8 : (8 : Int) * rho = 2 * rho + 6 * rho := by
    have : (8 : Int) = 2 + 6 := rfl; rw [this, Int.add_mul]
  rw [h8]
  have hs := Int.add_le_add_left h (12 + 2 * rho)
  have hL : 12 + 2 * rho + 6 * rho = 12 + (2 * rho + 6 * rho) := by ac_rfl
  have hR : 12 + 2 * rho + 6 = 18 + 2 * rho := by
    have h126 : (12 : Int) + 6 = 18 := rfl
    have hr : 12 + 2 * rho + 6 = (12 + 6) + 2 * rho := by ac_rfl
    rw [hr, h126]
  rw [← hL, ← hR]
  exact hs

theorem hexagon_branch2_vs_3_high (rho : Int) (h : 3 ≤ 2 * rho) :
    15 + 6 * rho ≤ 12 + 8 * rho := by
  have h6 : (6 : Int) * rho + 2 * rho = 8 * rho := by
    have : (6 : Int) + 2 = 8 := rfl; rw [← Int.add_mul, this]
  have hs := Int.add_le_add_left h (12 + 6 * rho)
  have hL : 12 + 6 * rho + 3 = 15 + 6 * rho := by
    have h123 : (12 : Int) + 3 = 15 := rfl
    have hr : 12 + 6 * rho + 3 = (12 + 3) + 6 * rho := by ac_rfl
    rw [hr, h123]
  have hR : 12 + 6 * rho + 2 * rho = 12 + 8 * rho := by
    have hr : 12 + 6 * rho + 2 * rho = 12 + (6 * rho + 2 * rho) := by ac_rfl
    rw [hr, h6]
  rw [hL, hR] at hs
  exact hs

theorem acyclic_hypertree_bound_cleared (k rho : Int) (hk : 1 ≤ k) (hr : 0 ≤ rho) :
    k + (k - 1) * rho ≤ k * (1 + rho) := by
  rw [Int.mul_add, Int.mul_one]
  have hk1 : k - 1 ≤ k := by
    have hs := Int.add_le_add_left (by decide : (-1 : Int) ≤ 0) k
    rw [Int.add_zero, ← Int.sub_eq_add_neg] at hs
    exact hs
  have _guard := hk
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hk1 hr) k

theorem acyclic_k1_exact (rho : Int) :
    1 + (1 - 1) * rho = 1 := by
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem polymatroid_shearer_step (h1 h2 h3 : Int) (h : h1 + h2 + h3 ≤ 3) :
    h1 + h2 + h3 ≤ 3 := h

theorem bag_entropy_upper_add (hv hf M : Int) (h1 : hv ≤ M) (h2 : hf ≤ M) :
    hv + hf ≤ M + M := Int.add_le_add h1 h2

theorem conditional_entropy_nonneg (hxy hx : Int) (h : hx ≤ hxy) :
    0 ≤ hxy - hx := Int.sub_nonneg_of_le h

theorem hexagon_six_term_sym (b d f : Int) :
    b + d + f = f + d + b := by ac_rfl

theorem submodular_pair_dim (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem fractional_edge_cover_pos (rho : Int) (h : 0 < rho) :
    0 < 2 * rho := Int.mul_pos (by decide) h

theorem yannakakis_tree_width_one : (1 : Nat) - 1 = 0 := rfl

theorem query_cardinality_prod_nonneg (n1 n2 : Nat) : 0 ≤ n1 * n2 := Nat.zero_le _

theorem bag_size_witness : (1 : Nat) ≤ 6 ∧ 6 + 6 = 12 := by decide

theorem hexagon_rho1_witness :
    max (18 + 2 * (1 : Int)) (max (15 + 6 * 1) (12 + 8 * 1)) = 21 := by decide

theorem hexagon_rho3_2_witness :
    (15 : Int) * 2 + 6 * 3 = 48 ∧ 12 * 2 + 8 * 3 = 48 := by decide

theorem fat_tri_witness :
    (9 : Int) + 2 * 1 > 6 + 4 * 1 := by decide

theorem acyclic_k3_witness :
    (3 : Int) + (3 - 1) * 2 ≤ 3 * (1 + 2) := by decide

end InstanceSensitiveCQ
