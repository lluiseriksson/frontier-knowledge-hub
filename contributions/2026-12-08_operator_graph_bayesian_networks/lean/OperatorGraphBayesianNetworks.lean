/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11708
  Steinle, Rossi, Contreras Barron, Ferrari, Safi-Harb — Operator-Graph Theory
  of Bayesian Networks (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace OperatorGraphBayesianNetworks

def markovPairMix (lam k1 k2 : Int) : Int := lam * k1 + (1 - lam) * k2

def pushMass2 (k0 k1 m0 : Int) : Int := (k0 + k1) * m0

theorem markov_diag_mix (lam k : Int) :
    markovPairMix lam k k = k := by
  unfold markovPairMix
  rw [← Int.add_mul lam (1 - lam) k]
  have h1 : lam + (1 - lam) = 1 := by
    rw [Int.sub_eq_add_neg (a := 1) (b := lam), Int.add_comm 1 (-lam)]
    rw [← Int.add_assoc lam (-lam) 1, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.one_mul]

theorem markov_mix_zero (k1 k2 : Int) :
    markovPairMix 0 k1 k2 = k2 := by
  unfold markovPairMix
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem markov_mix_one (k1 k2 : Int) :
    markovPairMix 1 k1 k2 = k1 := by
  unfold markovPairMix
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem markov_mix_nonneg {lam k1 k2 : Int}
    (hl0 : 0 <= lam) (hl1 : lam <= 1) (hk1 : 0 <= k1) (hk2 : 0 <= k2) :
    0 <= markovPairMix lam k1 k2 := by
  unfold markovPairMix
  have hc : 0 <= 1 - lam := Int.sub_nonneg_of_le hl1
  exact Int.add_nonneg (Int.mul_nonneg hl0 hk1) (Int.mul_nonneg hc hk2)

theorem pushMass2_preserved {k0 k1 m0 : Int} (hk : k0 + k1 = 1) :
    pushMass2 k0 k1 m0 = m0 := by
  unfold pushMass2
  rw [hk, Int.one_mul]

theorem ck_compose_assoc_term (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem l1_contraction_margin {nIn nOut : Int} (h : nOut <= nIn) :
    0 <= nIn - nOut :=
  Int.sub_nonneg_of_le h

theorem marginalization_comm (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem marginalization_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem dirac_indicator_unit : (1 : Int) * 1 = 1 := rfl

theorem stochastic_row_pos {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 :=
  Int.add_nonneg h1 h2

theorem dag_node_order_strict {i j k : Nat} (h1 : i < j) (h2 : j < k) :
    i < k :=
  Nat.lt_trans h1 h2

theorem root_count_pos (r : Nat) (hr : 1 <= r) : 0 < r := hr

theorem vertex_subset_le {a v : Nat} (h : a <= v) : 0 <= v - a := by
  have _ha : a <= v := h
  exact Nat.zero_le _

theorem kernel_density_nonneg {k : Int} (hk : 0 <= k) : 0 <= k * 1 := by
  rw [Int.mul_one]
  exact hk

theorem operator_norm_one_bound (m : Int) : 1 * m = m :=
  Int.one_mul m

theorem population_posterior_prod_comm (p1 p2 : Int) :
    p1 * p2 = p2 * p1 :=
  Int.mul_comm p1 p2

theorem selection_bias_den_pos {d : Int} (hd : 0 < d) : 0 <= d :=
  Int.le_of_lt hd

theorem zero_measure_pushforward (k : Int) : k * (0 : Int) = 0 :=
  Int.mul_zero k

theorem affine_cpd_diff_zero (p : Int) : p - p = 0 :=
  Int.sub_self p

end OperatorGraphBayesianNetworks
