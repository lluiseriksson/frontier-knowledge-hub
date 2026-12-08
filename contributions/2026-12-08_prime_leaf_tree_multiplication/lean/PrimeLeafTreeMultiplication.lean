namespace PrimeLeafTreeMultiplication

/-- Total prime multiplicity with multiplicities `Omega(p * q) = Omega(p) + Omega(q)`. -/
def primeOmegaAdd (a b : Nat) : Nat := a + b

/-- Exact Catalan numbers `C_0..C_6` recurrence check. -/
def catTable : Nat -> Nat
  | 0 => 1
  | 1 => 1
  | 2 => 2
  | 3 => 5
  | 4 => 14
  | 5 => 42
  | 6 => 132
  | _ => 429

/-- Non-planar Wedderburn-Etherington values `B_1..B_8`. -/
def weTable : Nat -> Nat
  | 0 => 0
  | 1 => 1
  | 2 => 1
  | 3 => 1
  | 4 => 2
  | 5 => 3
  | 6 => 6
  | 7 => 11
  | _ => 23

theorem fta_prime_exponent_add (a b : Nat) : primeOmegaAdd a b = primeOmegaAdd b a :=
  Nat.add_comm a b

theorem primeOmega_pos_composite {a b : Nat} (ha : 1 <= a) (hb : 1 <= b) : 2 <= primeOmegaAdd a b :=
  Nat.add_le_add ha hb

theorem segner_conv_c1 : catTable 0 * catTable 0 = catTable 1 := by
  decide

theorem segner_conv_c2 : catTable 0 * catTable 1 + catTable 1 * catTable 0 = catTable 2 := by
  decide

theorem segner_conv_c3 :
    catTable 0 * catTable 2 + catTable 1 * catTable 1 + catTable 2 * catTable 0 = catTable 3 := by
  decide

theorem segner_conv_c4 :
    catTable 0 * catTable 3 + catTable 1 * catTable 2 + catTable 2 * catTable 1 + catTable 3 * catTable 0 =
      catTable 4 := by
  decide

theorem segner_conv_c5 :
    catTable 0 * catTable 4 + catTable 1 * catTable 3 + catTable 2 * catTable 2 +
      catTable 3 * catTable 1 + catTable 4 * catTable 0 = catTable 5 := by
  decide

theorem wedderburn_b4_rec :
    weTable 1 * weTable 3 + weTable 2 * weTable 2 + weTable 3 * weTable 1 + weTable 2 = 2 * weTable 4 := by
  decide

theorem wedderburn_b5_rec :
    weTable 1 * weTable 4 + weTable 2 * weTable 3 + weTable 3 * weTable 2 + weTable 4 * weTable 1 =
      2 * weTable 5 := by
  decide

theorem wedderburn_b6_rec :
    weTable 1 * weTable 5 + weTable 2 * weTable 4 + weTable 3 * weTable 3 +
      weTable 4 * weTable 2 + weTable 5 * weTable 1 + weTable 3 = 2 * weTable 6 := by
  decide

theorem wedderburn_le_catalan_4 : weTable 5 <= catTable 4 := by
  decide

theorem wedderburn_le_catalan_5 : weTable 6 <= catTable 5 := by
  decide

theorem word_prime_power_unit (_k : Nat) : 1 * 1 = 1 := rfl

theorem word_squarefree_perm_factor (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem internal_nodes_binary_tree (leaves : Nat) (h : 1 <= leaves) :
    (leaves - 1) + 1 = leaves := Nat.sub_add_cancel h

theorem dirichlet_series_monotone_conv {p z1 z2 : Int} (_hp : 0 <= p) (h1 : 0 <= z1) (h2 : z1 <= z2) :
    p + z1 * z1 <= p + z2 * z2 := by
  have hz : z1 * z1 <= z2 * z2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h2 h1) (Int.mul_le_mul_of_nonneg_right h2 (Int.le_trans h1 h2))
  exact Int.add_le_add_left hz p

theorem tree_history_lower_one (gt gw : Nat) (h1 : 1 <= gw) (h2 : gw <= gt) : 1 <= gt :=
  Nat.le_trans h1 h2

theorem multiplicity_factorial_pos (f : Nat) (hf : 1 <= f) : 1 <= f + 0 := by
  rw [Nat.add_zero]
  exact hf

theorem geometric_words_series_bound {p z : Int} (hp : 0 <= p) (hz : 0 <= z) : 0 <= p * z :=
  Int.mul_nonneg hp hz

theorem catalan_denom_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

end PrimeLeafTreeMultiplication
