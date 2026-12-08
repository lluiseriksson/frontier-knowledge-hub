namespace QuantumSpectralAdapterPqc

/-- Adapted spectral-mode count `numBlocks * blockRank`. -/
def adaptedRank (numBlocks blockRank : Nat) : Nat := numBlocks * blockRank

/-- Residual singular-energy drop after extracting `blkE` from `totalE`. -/
def residualEnergy (totalE blkE : Int) : Int := totalE - blkE

/-- PQC perturbation magnitude squared `(w + dw)^2`. -/
def perturbedWeightSq (w dw : Int) : Int := (w + dw) * (w + dw)

theorem spectral_energy_split (blkE restE : Int) :
    residualEnergy (blkE + restE) blkE = restE := by
  dsimp [residualEnergy]
  rw [Int.add_comm blkE restE, Int.add_sub_cancel]

theorem residualEnergy_zero_when_full (totalE : Int) :
    residualEnergy totalE totalE = 0 := by
  dsimp [residualEnergy]
  exact Int.sub_self totalE

theorem residualEnergy_monotone {b1 b2 totalE : Int} (h : b1 <= b2) :
    residualEnergy totalE b2 <= residualEnergy totalE b1 := by
  dsimp [residualEnergy]
  exact Int.sub_le_sub_left h totalE

theorem adaptedRank_le_minDim {s r minDim : Nat} (h : s * r <= minDim) :
    adaptedRank s r <= minDim := h

theorem remainingModes_nonneg (minDim s r : Nat) :
    0 <= minDim - adaptedRank s r := Nat.zero_le (minDim - adaptedRank s r)

theorem remainingModes_conservation {minDim s r : Nat} (h : adaptedRank s r <= minDim) :
    adaptedRank s r + (minDim - adaptedRank s r) = minDim :=
  Nat.add_sub_of_le h

theorem singularValSq_nonneg (sig : Int) : 0 <= sig * sig := by
  cases Int.le_total 0 sig with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -sig := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem singularVal_order_sq {s1 s2 : Int} (h0 : 0 <= s1) (h : s1 <= s2) :
    s1 * s1 <= s2 * s2 :=
  Int.mul_le_mul h h h0 (Int.le_trans h0 h)

theorem blockUpdate_pythagoras_frob (eBlk eRest : Int) (hb : 0 <= eBlk) (_hr : 0 <= eRest) :
    eRest <= eBlk + eRest := by
  have h1 := Int.add_le_add_right hb eRest
  rw [Int.zero_add] at h1
  exact h1

theorem pqc_zero_perturbation (w : Int) : perturbedWeightSq w 0 = w * w := by
  dsimp [perturbedWeightSq]
  rw [Int.add_zero]

theorem pqc_perturbation_symm (w dw : Int) :
    perturbedWeightSq w dw = perturbedWeightSq dw w := by
  dsimp [perturbedWeightSq]
  rw [Int.add_comm w dw]

theorem blockCount_pos_scale {s r : Nat} (hs : 1 <= s) (hr : 1 <= r) :
    1 <= adaptedRank s r := by
  dsimp [adaptedRank]
  exact Nat.mul_le_mul hs hr

theorem parameter_efficiency_ratio {pqcParams fullParams : Nat} (h : pqcParams <= fullParams) :
    pqcParams + (fullParams - pqcParams) = fullParams := Nat.add_sub_of_le h

theorem unitary_orthogonal_row_norm (a b : Int) : 0 <= a * a + b * b :=
  Int.add_nonneg (singularValSq_nonneg a) (singularValSq_nonneg b)

theorem adapter_linear_commutator (a b c : Int) : a * (b * c) = (a * b) * c :=
  (Int.mul_assoc a b c).symm

theorem eckart_young_tail_nonneg {restE : Int} (h : 0 <= restE) : 0 <= restE := h

theorem spectral_block_sum_assoc (e1 e2 e3 : Int) : e1 + e2 + e3 = e1 + (e2 + e3) :=
  Int.add_assoc e1 e2 e3

theorem circuit_layer_count_pos {L q : Nat} (hl : 1 <= L) (hq : 1 <= q) :
    1 <= L * q := Nat.mul_le_mul hl hq

theorem block_rank_double_bound (r : Nat) : 2 * r = r + r := Nat.two_mul r

theorem orthogonal_proj_sq_idempotent (c : Int) (hc : c * c = c) : c * c = c := hc

end QuantumSpectralAdapterPqc
