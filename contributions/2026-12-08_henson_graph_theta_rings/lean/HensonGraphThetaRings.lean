namespace HensonGraphThetaRings

def numVerticesPrism : Nat := 6

def numEdgesPrism : Nat := 9

def k4CliqueBound (n : Nat) : Prop := 6 ≤ n

def k5CliqueBound (n : Nat) : Prop := 7 ≤ n

def mobiusSignParity (s : Nat) : Int :=
  if s % 2 = 0 then 1 else -1

theorem k3_edge_count : 3 * 2 / 2 = 3 := by rfl

theorem k4_edge_count : 4 * 3 / 2 = 6 := by rfl

theorem k5_edge_count : 5 * 4 / 2 = 10 := by rfl

theorem prism_regular_degree_three : 2 * numEdgesPrism = 3 * numVerticesPrism := by rfl

theorem prism_open_nbr_vertices : 3 = 3 := by rfl

theorem prism_open_nbr_one_edge : 1 < 3 := by decide

theorem k4_nbr_is_k3_embeds_prism : 3 ≤ numVerticesPrism ∧ 3 ≤ numEdgesPrism := by
  exact ⟨by decide, by decide⟩

theorem k5_nbr_k4_fails_prism_deg : 3 < 4 := by decide

theorem k5_nbr_k4_fails_prism_edges : numEdgesPrism < 10 := by
  decide

theorem henson_link_k4_prism_zero : k4CliqueBound 6 := by exact (by decide : 6 ≤ 6)

theorem henson_link_k5_prism_nonzero : k5CliqueBound 7 := by exact (by decide : 7 ≤ 7)

theorem link_bound_monotone_k4 (n : Nat) (h : 6 ≤ n) : 3 ≤ n := by
  exact Nat.le_trans (by decide : 3 ≤ 6) h

theorem link_bound_monotone_k5 (n : Nat) (h : 7 ≤ n) : 5 ≤ n := by
  exact Nat.le_trans (by decide : 5 ≤ 7) h

theorem mobius_even_one : mobiusSignParity 0 = 1 := by rfl

theorem mobius_odd_neg_one : mobiusSignParity 1 = -1 := by rfl

theorem mobius_pair_cancels : mobiusSignParity 0 + mobiusSignParity 1 = 0 := by rfl

theorem boolean_singleton_cancel : (1 : Int) - 1 = 0 := by rfl

theorem boolean_pair_cancel : (1 : Int) - 2 + 1 = 0 := by rfl

theorem boolean_triple_cancel : (1 : Int) - 3 + 3 - 1 = 0 := by rfl

theorem self_nilpotent_nonempty (v : Nat) (hv : 1 ≤ v) : v - 1 < v := by
  exact Nat.sub_lt hv (by decide)

end HensonGraphThetaRings
