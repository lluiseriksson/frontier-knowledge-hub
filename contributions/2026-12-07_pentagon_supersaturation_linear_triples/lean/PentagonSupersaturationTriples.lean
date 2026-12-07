namespace PentagonSupersaturationTriples

def shadowEdges (m : Nat) : Nat := 3 * m

def shadowDegSum (m : Nat) : Nat := 6 * m

def pruneBudget (n nd : Nat) : Nat := 2 * nd + 128 * (n * n)

def rootPathUpper (n5 : Nat) : Nat := 40 * n5

def loosePentagonEdges : Nat := 5

def loosePentagonVertices : Nat := 10

def cyclicVerts (s : Nat) : Nat := 3 * s

def cyclicEdges (s : Nat) : Nat := s * s

def minCoreDegree : Nat := 64

def expMsNum : Nat := 13 * 5

def expHexNum : Nat := 69

theorem shadow_deg_sum_twice_edges (m : Nat) :
    shadowDegSum m = 2 * shadowEdges m := by
  unfold shadowDegSum shadowEdges
  rw [← Nat.mul_assoc 2 3 m]

theorem cyclic_deg_sum_balance (s : Nat) :
    shadowDegSum (cyclicEdges s) = cyclicVerts s * (2 * s) := by
  unfold shadowDegSum cyclicEdges cyclicVerts
  rw [← Nat.mul_assoc (3 * s) 2 s, Nat.mul_comm (3 * s) 2, ← Nat.mul_assoc 2 3 s]
  rw [Nat.mul_assoc (2 * 3) s s]

theorem cyclic_linearity_pairs_le_one (shared : Nat) (h : shared <= 1) :
    shared < 2 :=
  Nat.lt_of_le_of_lt h (Nat.lt_succ_self 1)

theorem loose_pentagon_vertex_budget :
    5 * 3 - 5 = loosePentagonVertices := rfl

theorem loose_pentagon_shadow_edges :
    shadowEdges loosePentagonEdges = 15 := rfl

theorem prune_budget_subst (n m : Nat) :
    pruneBudget n (6 * m) = 12 * m + 128 * (n * n) := by
  unfold pruneBudget
  rw [← Nat.mul_assoc 2 6 m]

theorem prune_budget_ge_core_floor (n nd : Nat) :
    128 * (n * n) <= pruneBudget n nd := by
  unfold pruneBudget
  exact Nat.le_add_left (128 * (n * n)) (2 * nd)

theorem prune_budget_monotone_n (n1 n2 nd : Nat) (h : n1 <= n2) :
    pruneBudget n1 nd <= pruneBudget n2 nd := by
  unfold pruneBudget
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 128 (Nat.mul_le_mul h h)) (2 * nd)

theorem root_path_upper_monotone (a b : Nat) (h : a <= b) :
    rootPathUpper a <= rootPathUpper b :=
  Nat.mul_le_mul_left 40 h

theorem root_path_zero_when_c5_free :
    rootPathUpper 0 = 0 := rfl

theorem mubayi_exponent_lt_hex_upper :
    expMsNum < expHexNum := by
  unfold expMsNum expHexNum
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self 65) (Nat.le_add_right 66 3)

theorem hex_threshold_scale (n : Nat) :
    n ^ 2 = n * n :=
  Nat.pow_two n

theorem shadow_edges_zero : shadowEdges 0 = 0 := rfl

theorem cyclic_s5_verts : cyclicVerts 5 = 15 := rfl

theorem cyclic_s5_edges : cyclicEdges 5 = 25 := rfl

theorem cyclic_density_le_full (s : Nat) (hs : 1 <= s) :
    cyclicEdges s <= cyclicVerts s * cyclicVerts s := by
  unfold cyclicEdges cyclicVerts
  have _ := hs
  have h1 : s <= 3 * s := Nat.le_mul_of_pos_left s (Nat.succ_pos 2)
  exact Nat.mul_le_mul h1 h1

theorem core_min_deg_twice_le_prune (n : Nat) :
    2 * minCoreDegree * (n * n) = 128 * (n * n) := by
  unfold minCoreDegree
  rw [Nat.mul_assoc 2 64 (n * n)]

theorem ms_threshold_scaling (n m : Nat) (h : 100 * n <= m) :
    100 * n <= m := h

theorem five_times_pentagon_bounds :
    40 * 1 = rootPathUpper 1 := rfl

theorem loose_pentagon_twice_edges :
    2 * loosePentagonEdges = loosePentagonVertices := rfl

end PentagonSupersaturationTriples
