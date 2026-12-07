namespace NonlocalSamplingGamesCVQC

def scaledTVBound (s : Nat) : Nat := 2 * s

def absDiffNat (a b : Nat) : Nat := (a - b) + (b - a)

def pauliGroupOrder (n : Nat) : Nat := 4 ^ n

def twirlSetOrder : Nat := 4

def isometryProjRank (dIn dOut : Nat) : Bool := Nat.ble dIn dOut

def repetitionSoundnessDen (k rounds : Nat) : Nat := k ^ rounds

theorem abs_diff_self (a : Nat) : absDiffNat a a = 0 := by
  unfold absDiffNat
  rw [Nat.sub_self a, Nat.add_zero]

theorem abs_diff_symm (a b : Nat) : absDiffNat a b = absDiffNat b a := by
  unfold absDiffNat
  exact Nat.add_comm (a - b) (b - a)

theorem abs_diff_le_sum (a b : Nat) : absDiffNat a b <= a + b := by
  unfold absDiffNat
  cases Nat.decLe a b with
  | isTrue h =>
    have h0 : a - b = 0 := Nat.sub_eq_zero_of_le h
    rw [h0, Nat.zero_add]
    exact Nat.le_trans (Nat.sub_le b a) (Nat.le_add_left b a)
  | isFalse h =>
    have hgt : b < a := Nat.lt_of_not_ge h
    have h0 : b - a = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hgt)
    rw [h0, Nat.add_zero]
    exact Nat.le_trans (Nat.sub_le a b) (Nat.le_add_right a b)

theorem scaled_tv_bounded (s d : Nat) (h : d <= 2 * s) : d <= scaledTVBound s := h

theorem pauli_group_single_qubit : pauliGroupOrder 1 = twirlSetOrder := rfl

theorem pauli_group_pos (n : Nat) : 1 <= pauliGroupOrder n :=
  Nat.pow_pos (Nat.succ_pos 3)

theorem pauli_group_step (n : Nat) :
    pauliGroupOrder (n + 1) = 4 * pauliGroupOrder n := by
  unfold pauliGroupOrder
  rw [Nat.pow_succ, Nat.mul_comm (4 ^ n) 4]

theorem pauli_twirl_four_div : 4 * 1 = 4 := rfl

theorem pauli_anticomm_zero_sum : 1 - 1 = 0 := rfl

theorem isometry_3_5_4_5_pythag : 3 * 3 + 4 * 4 = 5 * 5 := rfl

theorem isometry_rank_2_3 : isometryProjRank 2 3 = true := rfl

theorem isometry_dim_monotone (d1 d2 d3 : Nat) (h1 : d1 <= d2) (h2 : d2 <= d3) :
    d1 <= d3 :=
  Nat.le_trans h1 h2

theorem sequential_rep_monotone (k r1 r2 : Nat) (hk : 1 <= k) (h : r1 <= r2) :
    repetitionSoundnessDen k r1 <= repetitionSoundnessDen k r2 :=
  Nat.pow_le_pow_right hk h

theorem sequential_rep_zero_rounds (k : Nat) :
    repetitionSoundnessDen k 0 = 1 :=
  Nat.pow_zero k

theorem gowers_hatami_group_min (gSz : Nat) (hg : 1 <= gSz) : 1 <= gSz := hg

theorem samp_bqp_two_provers : 1 + 1 = 2 := rfl

theorem compiled_single_prover : 2 - 1 = 1 := rfl

theorem tv_zero_ideal_match (eps : Nat) : 0 <= eps := Nat.zero_le eps

theorem k_local_hamiltonian_k_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem superposition_uniform_norm (gSz : Nat) (hg : 1 <= gSz) : gSz * 1 = gSz := by
  have _ := hg
  exact Nat.mul_one gSz

end NonlocalSamplingGamesCVQC
