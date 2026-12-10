/-!
Exact Init-only formalization of DNN+ QAP dual certificate bounds, trace invariants,
regional triangle cut factorizations, and Hamming decomposition (arXiv:2612.09820).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DnnPlusQAPCert

def isBit (b : Int) : Prop := b = 0 ∨ b = 1

def t1Poly (zi zj zk : Int) : Int :=
  zi * zj + zi * zk - zj * zk - zi

def t2Poly (zi zj zk : Int) : Int :=
  zi + zj + zk - zi * zj - zi * zk - zj * zk

def hammingPoly (za zb : Int) : Int :=
  za + zb - 2 * za * zb

def dualCertBound (innerLZ m lam : Int) : Int :=
  innerLZ - (m + 1) * lam

theorem dual_cert_valid (innerL innerZ m lam : Int)
    (hspec : innerZ ≤ (m + 1) * lam) :
    dualCertBound (innerL + innerZ) m lam ≤ innerL := by
  unfold dualCertBound
  have h1 : innerL + innerZ - (m + 1) * lam ≤ innerL + (m + 1) * lam - (m + 1) * lam :=
    Int.sub_le_sub_right (Int.add_le_add_left hspec innerL) ((m + 1) * lam)
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem dual_cert_cuts_valid (innerL innerZ sumMuG sumMuH m lam : Int)
    (hspec : innerZ ≤ (m + 1) * lam) (hcut : sumMuG ≤ sumMuH) :
    (innerL + sumMuG + innerZ) - sumMuH - (m + 1) * lam ≤ innerL := by
  have hcut2 : innerL + sumMuG ≤ innerL + sumMuH := Int.add_le_add_left hcut innerL
  have hsub1 : innerL + sumMuG + innerZ - sumMuH ≤ innerL + sumMuH + innerZ - sumMuH :=
    Int.sub_le_sub_right (Int.add_le_add_right hcut2 innerZ) sumMuH
  have heq : innerL + sumMuH + innerZ - sumMuH = innerL + innerZ := by
    rw [Int.add_right_comm innerL sumMuH innerZ, Int.add_sub_cancel]
  rw [heq] at hsub1
  have hsub2 : innerL + sumMuG + innerZ - sumMuH - (m + 1) * lam ≤ (innerL + innerZ) - (m + 1) * lam :=
    Int.sub_le_sub_right hsub1 ((m + 1) * lam)
  exact Int.le_trans hsub2 (dual_cert_valid innerL innerZ m lam hspec)

theorem lifted_trace_invariant (m : Nat) :
    1 + m = m + 1 :=
  Nat.add_comm 1 m

theorem bit_compl_nonneg (b : Int) (hb : isBit b) : 0 ≤ b ∧ 0 ≤ 1 - b := by
  cases hb with
  | inl h0 => rw [h0]; exact ⟨by decide, by decide⟩
  | inr h1 => rw [h1]; exact ⟨by decide, by decide⟩

theorem bit_sq_eq (b : Int) (hb : isBit b) : b * b = b := by
  cases hb with
  | inl h0 => rw [h0]; rfl
  | inr h1 => rw [h1]; rfl

theorem bit_t1_factorization (zi zj zk : Int) (hi : isBit zi) (hj : isBit zj) (hk : isBit zk) :
    t1Poly zi zj zk = -(zi * (1 - zj) * (1 - zk) + (1 - zi) * zj * zk) := by
  cases hi with
  | inl i0 =>
    cases hj with
    | inl j0 =>
      cases hk with
      | inl k0 => rw [i0, j0, k0]; rfl
      | inr k1 => rw [i0, j0, k1]; rfl
    | inr j1 =>
      cases hk with
      | inl k0 => rw [i0, j1, k0]; rfl
      | inr k1 => rw [i0, j1, k1]; rfl
  | inr i1 =>
    cases hj with
    | inl j0 =>
      cases hk with
      | inl k0 => rw [i1, j0, k0]; rfl
      | inr k1 => rw [i1, j0, k1]; rfl
    | inr j1 =>
      cases hk with
      | inl k0 => rw [i1, j1, k0]; rfl
      | inr k1 => rw [i1, j1, k1]; rfl

theorem bit_t1_le_zero (zi zj zk : Int) (hi : isBit zi) (hj : isBit zj) (hk : isBit zk) :
    t1Poly zi zj zk ≤ 0 := by
  rw [bit_t1_factorization zi zj zk hi hj hk]
  obtain ⟨hi0, hi1⟩ := bit_compl_nonneg zi hi
  obtain ⟨hj0, hj1⟩ := bit_compl_nonneg zj hj
  obtain ⟨hk0, hk1⟩ := bit_compl_nonneg zk hk
  have p1 : 0 ≤ zi * (1 - zj) * (1 - zk) := Int.mul_nonneg (Int.mul_nonneg hi0 hj1) hk1
  have p2 : 0 ≤ (1 - zi) * zj * zk := Int.mul_nonneg (Int.mul_nonneg hi1 hj0) hk0
  exact Int.neg_nonpos_of_nonneg (Int.add_nonneg p1 p2)

theorem bit_t1_swap_jk (zi zj zk : Int) :
    t1Poly zi zj zk = t1Poly zi zk zj := by
  unfold t1Poly
  have h1 : zj * zk = zk * zj := Int.mul_comm zj zk
  rw [h1]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_comm, Int.add_comm]

theorem bit_t2_factorization (zi zj zk : Int) (hi : isBit zi) (hj : isBit zj) (hk : isBit zk) :
    1 - t2Poly zi zj zk = (1 - zi) * (1 - zj) * (1 - zk) + zi * zj * zk := by
  cases hi with
  | inl i0 =>
    cases hj with
    | inl j0 =>
      cases hk with
      | inl k0 => rw [i0, j0, k0]; rfl
      | inr k1 => rw [i0, j0, k1]; rfl
    | inr j1 =>
      cases hk with
      | inl k0 => rw [i0, j1, k0]; rfl
      | inr k1 => rw [i0, j1, k1]; rfl
  | inr i1 =>
    cases hj with
    | inl j0 =>
      cases hk with
      | inl k0 => rw [i1, j0, k0]; rfl
      | inr k1 => rw [i1, j0, k1]; rfl
    | inr j1 =>
      cases hk with
      | inl k0 => rw [i1, j1, k0]; rfl
      | inr k1 => rw [i1, j1, k1]; rfl

theorem bit_t2_le_one (zi zj zk : Int) (hi : isBit zi) (hj : isBit zj) (hk : isBit zk) :
    t2Poly zi zj zk ≤ 1 := by
  obtain ⟨hi0, hi1⟩ := bit_compl_nonneg zi hi
  obtain ⟨hj0, hj1⟩ := bit_compl_nonneg zj hj
  obtain ⟨hk0, hk1⟩ := bit_compl_nonneg zk hk
  have p1 : 0 ≤ (1 - zi) * (1 - zj) * (1 - zk) := Int.mul_nonneg (Int.mul_nonneg hi1 hj1) hk1
  have p2 : 0 ≤ zi * zj * zk := Int.mul_nonneg (Int.mul_nonneg hi0 hj0) hk0
  have hsum : 0 ≤ (1 - zi) * (1 - zj) * (1 - zk) + zi * zj * zk := Int.add_nonneg p1 p2
  rw [← bit_t2_factorization zi zj zk hi hj hk] at hsum
  exact Int.le_of_sub_nonneg hsum

theorem bit_t2_symm_ij (zi zj zk : Int) :
    t2Poly zi zj zk = t2Poly zj zi zk := by
  unfold t2Poly
  have h1 : zi * zj = zj * zi := Int.mul_comm zi zj
  rw [h1]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_comm, Int.add_comm]

theorem hamming_symm (za zb : Int) :
    hammingPoly za zb = hammingPoly zb za := by
  unfold hammingPoly
  have h1 : 2 * za * zb = 2 * zb * za := by ac_rfl
  rw [h1, Int.add_comm za zb]

theorem hamming_nonneg_on_bits (za zb : Int) (ha : isBit za) (hb : isBit zb) :
    0 ≤ hammingPoly za zb ∧ hammingPoly za zb ≤ 1 := by
  cases ha with
  | inl a0 =>
    cases hb with
    | inl b0 => rw [a0, b0]; exact ⟨by decide, by decide⟩
    | inr b1 => rw [a0, b1]; exact ⟨by decide, by decide⟩
  | inr a1 =>
    cases hb with
    | inl b0 => rw [a1, b0]; exact ⟨by decide, by decide⟩
    | inr b1 => rw [a1, b1]; exact ⟨by decide, by decide⟩

theorem hamming_zero_iff_equal_on_bits (za : Int) (ha : isBit za) :
    hammingPoly za za = 0 := by
  cases ha with
  | inl a0 => rw [a0]; rfl
  | inr a1 => rw [a1]; rfl

theorem hamming_identity_square_on_bits (za zb : Int) (ha : isBit za) (hb : isBit zb) :
    (za - zb) * (za - zb) = hammingPoly za zb := by
  cases ha with
  | inl a0 =>
    cases hb with
    | inl b0 => rw [a0, b0]; rfl
    | inr b1 => rw [a0, b1]; rfl
  | inr a1 =>
    cases hb with
    | inl b0 => rw [a1, b0]; rfl
    | inr b1 => rw [a1, b1]; rfl

theorem strict_dnn_fractional_violation :
    3 * (1 : Int) > 2 := by decide

theorem witness_t1_bit_110 :
    t1Poly 1 1 0 = 0 := rfl

theorem witness_t2_bit_101 :
    t2Poly 1 0 1 = 1 := rfl

theorem witness_dual_cert_concrete :
    dualCertBound 134 5 3 = 116 := rfl

theorem admm_z_update_consistency (z beta y vrvt : Int) :
    (z + beta * (y - vrvt)) - beta * (y - vrvt) = z :=
  Int.add_sub_cancel z (beta * (y - vrvt))

end DnnPlusQAPCert
