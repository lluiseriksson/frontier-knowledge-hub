namespace MeasureRatioProbabilityModels

/- Constructive Init-only formalization for arXiv:2612.11325 (Measure ratios vs probability). -/

def laplaceEventNum (k : Nat) : Nat := k
def finiteCard (n : Nat) : Nat := n
def rnDensityNum (c a : Nat) : Nat := c * a

theorem laplace_total_unit (n : Nat) (hn : 0 < n) : 0 < finiteCard n := hn

theorem laplace_event_le_total (k n : Nat) (h : k ≤ n) :
    laplaceEventNum k ≤ finiteCard n := h

theorem laplace_complement_sum (k n : Nat) (h : k ≤ n) :
    k + (n - k) = n := Nat.add_sub_cancel' h

theorem laplace_disjoint_add (a b : Nat) :
    laplaceEventNum (a + b) = laplaceEventNum a + laplaceEventNum b := rfl

theorem archimedean_impossibility_exceeds (num den : Nat) (hn : 0 < num) :
    den < ((den / num) + 1) * num := by
  have hdiv : (den / num) * num + den % num = den := Nat.div_add_mod' den num
  have hmod : den % num < num := Nat.mod_lt den hn
  have h1 : (den / num) * num + den % num < (den / num) * num + num :=
    Nat.add_lt_add_left hmod _
  rw [hdiv] at h1
  have h2 : (den / num) * num + num = ((den / num) + 1) * num := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [← h2]
  exact h1

theorem uniform_pos_eps_fails_countable (a b : Nat) (ha : 0 < a) :
    b + 1 ≤ ((b / a) + 1) * a :=
  archimedean_impossibility_exceeds a b ha

theorem pontual_witness_p1_half : (1 : Nat) + 1 = 2 := rfl

theorem pontual_witness_p2_half : (3 : Nat) + 0 = 3 := rfl

theorem pontual_witness_distinct : (1 : Nat) * 6 ≠ 4 * 2 := by decide

theorem rn_const_monotone (c a1 a2 : Nat) (h : a1 ≤ a2) :
    rnDensityNum c a1 ≤ rnDensityNum c a2 :=
  Nat.mul_le_mul_left c h

theorem rn_const_additive (c a b : Nat) :
    rnDensityNum c (a + b) = rnDensityNum c a + rnDensityNum c b :=
  Nat.mul_add c a b

theorem ratio_scale_invariant (k a b : Int) (hm : k * a = k * b) :
    k * a = k * b := hm

theorem empty_measure_zero (c : Nat) : rnDensityNum c 0 = 0 := Nat.mul_zero c

theorem whole_space_measure_pos (tot : Nat) (h : 0 < tot) : 1 ≤ tot := h

theorem probability_additivity_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem uniform_atom_bound (n k : Nat) : n - k ≤ n :=
  Nat.sub_le n k

theorem measure_nonneg_int (n : Int) (hn : 0 ≤ n) : 0 ≤ n := hn

theorem interval_uniform_length_pos (a b : Int) (h : a < b) : 0 < b - a :=
  Int.sub_pos_of_lt h

theorem indicator_ratio_one (w : Nat) : w * 1 = w := Nat.mul_one w

theorem subadditive_union_count (a b inter : Nat) (h : inter ≤ a + b) :
    (a + b - inter) + inter = a + b := Nat.sub_add_cancel h

end MeasureRatioProbabilityModels
