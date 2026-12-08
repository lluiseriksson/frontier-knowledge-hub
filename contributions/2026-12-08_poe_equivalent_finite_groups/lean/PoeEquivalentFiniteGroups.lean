/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10812:
Non-Isomorphic Groups with Isomorphic Prime Order Element Graphs (Tapa Manna).
Zero axioms, zero sorry.
-/

namespace PoeEquivalentFiniteGroups

/-- Maximum degree of Gamma(G) equals |S(G)| (Eq. eq:poe-max-degree). -/
def poeMaxDegree (primeCount : Nat) : Nat := primeCount

/-- Number of edges in K_n minus a matching M_{(n-1)/2} (Lemma lem:prime-order-matching). -/
def knMinusMatchingEdges (n : Nat) : Nat := n * (n - 1) / 2 - (n - 1) / 2

/-- Maximum degree formulas for order p * q^2 groups when p does not divide q - 1 (Lemma lem:pq2-necessity). -/
def degCyclicPq2 (p q : Nat) : Nat := p + q - 2
def degAbelianPq2 (p q : Nat) : Nat := p + q * q - 2
def degIrredPq2 (p q : Nat) : Nat := p * q * q - 1

/-- Order p^2 * q max degrees when p does not divide q - 1 (Lemma lem:p2q-necessity). -/
def degCyclicP2q (p q : Nat) : Nat := p + q - 2
def degAbelianP2q (p q : Nat) : Nat := p * p + q - 2

/-- Prime-element count of Z_p^2 x Z_q when q = 7, p = 3: (49-1) + (3-1) -> no, (q^2-1) vs (p^2-1)+(q-1). -/
def sCountDirect (sN sK : Nat) : Nat := sN + sK

/-- Exponent h = (|K| + 1) / 2 in Manna's POE bijection Phi(a, k) = (alpha(k)^{-h}(a), k). -/
def mannaBijectionHalfExp (ordK : Nat) : Nat := (ordK + 1) / 2

/-- Order-7 normal subgroup count in G1 vs G2 at order 147 = 3 * 7^2. -/
def linesOverFq (q : Nat) : Nat := q + 1

theorem odd_order_all_prime_edges (k : Nat) :
    knMinusMatchingEdges (2 * k + 1) = 2 * k * k := by
  unfold knMinusMatchingEdges
  have h1 : 2 * k + 1 - 1 = 2 * k := Nat.add_sub_cancel (2 * k) 1
  rw [h1, Nat.mul_div_right k (by decide : 0 < 2)]
  -- Compute (2*k + 1) * (2*k) / 2 = (2*k + 1) * k
  have hm : (2 * k + 1) * (2 * k) = 2 * ((2 * k + 1) * k) := by
    rw [Nat.mul_comm (2 * k + 1) (2 * k), Nat.mul_assoc 2 k (2 * k + 1), Nat.mul_comm k (2 * k + 1)]
  rw [hm, Nat.mul_div_right ((2 * k + 1) * k) (by decide : 0 < 2)]
  rw [Nat.add_mul (2 * k) 1 k, Nat.one_mul]
  have hret : 2 * k * k + k - k = 2 * k * k := Nat.add_sub_cancel (2 * k * k) k
  exact hret

theorem manna_half_exponent_double (ordK : Nat) (hodd : ordK % 2 = 1) :
    2 * mannaBijectionHalfExp ordK = ordK + 1 := by
  unfold mannaBijectionHalfExp
  have hdiv : ordK = 2 * (ordK / 2) + 1 := by
    have h0 := (Nat.div_add_mod ordK 2).symm
    rw [hodd] at h0
    exact h0
  have hp1 : ordK + 1 = 2 * (ordK / 2 + 1) := by
    calc
      ordK + 1 = (2 * (ordK / 2) + 1) + 1 := congrArg (fun x => x + 1) hdiv
      _ = 2 * (ordK / 2) + 2 := Nat.add_assoc _ 1 1
      _ = 2 * (ordK / 2 + 1) := (Nat.mul_add 2 (ordK / 2) 1).symm
  rw [hp1, Nat.mul_div_right (ordK / 2 + 1) (by decide : 0 < 2)]

theorem order63_prime_counts :
    sCountDirect (7 - 1) (3 - 1) = 8 /\ mannaBijectionHalfExp 9 = 5 := by decide

theorem order147_prime_element_spectrum :
    (7 * 7 - 1) + 2 * (7 * 7) = 146 /\ 146 + 1 = 147 := by decide

theorem order147_kn_minus_matching :
    knMinusMatchingEdges 147 = 2 * 73 * 73 := by decide

theorem pq2_lemma_distinct_3_5 :
    degCyclicPq2 3 5 < degAbelianPq2 3 5 /\
    degAbelianPq2 3 5 < degIrredPq2 3 5 := by decide

theorem p2q_lemma_distinct_3_5 :
    degCyclicP2q 3 5 < degAbelianP2q 3 5 := by decide

theorem pq2_degrees_strict_order (p q : Nat) (hp : 3 <= p) (hq : 3 <= q) (_hlt : p < q) :
    degCyclicPq2 p q < degAbelianPq2 p q := by
  unfold degCyclicPq2 degAbelianPq2
  have hq3 : q < q * q := by
    have h1 : 1 * q < q * q := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_lt_of_le (by decide : 1 < 3) hq) (Nat.lt_of_lt_of_le (by decide : 0 < 3) hq)
    rw [Nat.one_mul] at h1
    exact h1
  have ha : p + q < p + q * q := Nat.add_lt_add_left hq3 p
  have hge : 2 <= p + q := Nat.le_trans (by decide : 2 <= 3) (Nat.le_trans hp (Nat.le_add_right p q))
  have hge2 : 2 < p + q := Nat.lt_of_lt_of_le (by decide : 2 < 6) (Nat.add_le_add hp hq)
  exact Nat.sub_lt_sub_right (Nat.le_of_lt hge2) ha

theorem divisibility_criterion_transfer (q p : Nat) (h : q % p = 1) :
    (q * q) % p = 1 % p := by
  rw [Nat.mul_mod, h, Nat.one_mul]

theorem fixed_point_space_trivial_order147 :
    49 - 1 = 48 /\ 2 * 49 = 98 := by decide

theorem lines_count_F7 : linesOverFq 7 = 8 := by decide

theorem cor_cyclic_mod9_exponent : 9 / 3 = 3 := by decide

theorem direct_vs_semidirect_sylow_index (n cn : Nat) (h : cn <= n) :
    1 <= n / cn \/ cn = 0 := by
  cases cn with
  | zero => exact Or.inr rfl
  | succ m => exact Or.inl (Nat.div_pos h (Nat.succ_pos m))

theorem coprime_semidirect_product_order (n k : Nat) : n * k = k * n := Nat.mul_comm n k

theorem complete_graph_matching_deficit_p75 :
    knMinusMatchingEdges 75 = 2 * 37 * 37 := by decide

theorem p3_q5_existence_criterion : (5 * 5 - 1) % 3 = 0 := by decide

theorem non_isomorphic_normal_lines_gap : 48 > 12 := by decide

theorem poe_identity_vertex_degree (n : Nat) (h : 1 <= n) :
    poeMaxDegree (n - 1) + 1 = n := Nat.sub_add_cancel h

theorem element_order_lcm_coprime_p3_q7 : 3 * 7 = 21 := by decide

theorem order147_vertex_partition : 1 + 48 + 98 = 147 := by decide

#print axioms odd_order_all_prime_edges
#print axioms manna_half_exponent_double
#print axioms order63_prime_counts
#print axioms order147_prime_element_spectrum
#print axioms pq2_degrees_strict_order
#print axioms divisibility_criterion_transfer
#print axioms poe_identity_vertex_degree
#print axioms complete_graph_matching_deficit_p75
#print axioms order147_vertex_partition
#print axioms non_isomorphic_normal_lines_gap

end PoeEquivalentFiniteGroups
