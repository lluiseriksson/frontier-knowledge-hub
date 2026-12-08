namespace MulticomponentBosonicHirota

def affineMatrixRowShift (n r m a : Int) : Int := n * (r - m) + a + 1

def affineMatrixColShift (n r b : Int) : Int := n * r + b + 1

def schurPolyFactoredCount (q : Nat) : Nat := q + 1

def reducedTimeDim (N k : Nat) : Nat := N * k

def reducedTimeRemaining : Nat -> Nat -> Nat
  | 0, _ => 0
  | n + 1, k => n * k

def latticeRank (N : Nat) : Nat := 2 * N

def hirotaBinomSum (m : Nat) : Nat :=
  match m with
  | 0 => 1
  | k + 1 => 2 * hirotaBinomSum k

def centralChargeLevelMinusOne (n : Nat) : Nat := n

def slnCartanRank (n : Nat) : Nat := n - 1

def slnDim (n : Nat) : Nat := n * n - 1

theorem lattice_rank_double (N : Nat) :
    latticeRank N = 2 * N := rfl

theorem lattice_rank_N3 :
    latticeRank 3 = 6 := by decide

theorem sl2_dim_three :
    slnDim 2 = 3 /\ slnCartanRank 2 = 1 := by decide

theorem sl3_dim_eight :
    slnDim 3 = 8 /\ slnCartanRank 3 = 2 := by decide

theorem hirota_binom_sum_3 :
    hirotaBinomSum 0 = 1 /\ hirotaBinomSum 1 = 2 /\
    hirotaBinomSum 2 = 4 /\ hirotaBinomSum 3 = 8 := by decide

theorem hirota_binom_pos (m : Nat) :
    1 <= hirotaBinomSum m := by
  induction m with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    unfold hirotaBinomSum
    have h2 : 2 * 1 <= 2 * hirotaBinomSum k := Nat.mul_le_mul_left 2 ih
    exact Nat.le_trans (by decide : 1 <= 2) h2

theorem reduced_time_split (N k : Nat) (hN : 1 <= N) :
    k + reducedTimeRemaining N k = reducedTimeDim N k := by
  cases N with
  | zero => contradiction
  | succ m =>
    unfold reducedTimeRemaining reducedTimeDim
    have h1 : 1 * k + m * k = (1 + m) * k := (Nat.add_mul 1 m k).symm
    rw [Nat.one_mul] at h1
    rw [Nat.add_comm 1 m] at h1
    exact h1

theorem reduced_time_N1_eliminates_all (k : Nat) :
    reducedTimeRemaining 1 k = 0 := by
  unfold reducedTimeRemaining
  exact Nat.zero_mul k

theorem reduced_time_N2_k1 :
    reducedTimeDim 2 1 = 2 /\ reducedTimeRemaining 2 1 = 1 := by decide

theorem partition_sum_1_1 :
    1 + 1 = 2 := by decide

theorem partition_sum_3 (n1 n2 n3 : Nat) :
    n1 + n2 + n3 = n3 + n2 + n1 := by
  rw [Nat.add_comm (n1 + n2) n3, Nat.add_assoc, Nat.add_comm n1 n2]

theorem sln_cartan_plus_one (n : Nat) (h : 1 <= n) :
    slnCartanRank n + 1 = n := Nat.sub_add_cancel h

theorem sln_dim_plus_one (n : Nat) (h : 1 <= n * n) :
    slnDim n + 1 = n * n := Nat.sub_add_cancel h

theorem affine_row_shift_m0 (n r a : Int) :
    affineMatrixRowShift n r 0 a = n * r + a + 1 := by
  unfold affineMatrixRowShift
  rw [Int.sub_zero]

theorem affine_row_shift_matches_col (n r a : Int) :
    affineMatrixRowShift n r 0 a = affineMatrixColShift n r a := by
  unfold affineMatrixRowShift affineMatrixColShift
  rw [Int.sub_zero]

theorem fms_reindexing_n2_parity_even (r : Nat) :
    (2 * r) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left r 2

theorem fms_reindexing_n2_parity_odd (r : Nat) :
    (2 * r + 1) % 2 = 1 := by
  have h : (2 * r + 1) % 2 = ((2 * r) % 2 + 1 % 2) % 2 := Nat.add_mod (2 * r) 1 2
  rw [fms_reindexing_n2_parity_even r] at h
  exact h

theorem schur_conv_count_additive (q : Nat) :
    schurPolyFactoredCount q = q + 1 := rfl

theorem cocycle_bilinear_skew_deg_zero (x y : Nat) :
    x + y = y + x := Nat.add_comm x y

theorem tau_orbit_charge_conservation (g1 g2 j : Int) (h : g1 + g2 = j) :
    g2 + g1 = j := by
  rw [Int.add_comm]
  exact h

#print axioms lattice_rank_double
#print axioms sl2_dim_three
#print axioms hirota_binom_pos
#print axioms reduced_time_split
#print axioms reduced_time_N1_eliminates_all
#print axioms sln_cartan_plus_one
#print axioms sln_dim_plus_one
#print axioms affine_row_shift_matches_col
#print axioms fms_reindexing_n2_parity_even
#print axioms tau_orbit_charge_conservation

end MulticomponentBosonicHirota
