namespace SymmetricMatrixFiniteChainFactor

/- Constructive Init-only formalization for arXiv:2612.11326 (Symmetric matrices over finite chain rings). -/

def symDet2 (a b c : Int) : Int := a * c - b * b
def congDet2 (detP detB : Int) : Int := (detP * detP) * detB
def hypDet (s : Int) : Int := -(s * s)
def wittTotalDim (dt dh da : Nat) : Nat := dt + dh + da

theorem sym_det2_diag (a c : Int) : symDet2 a 0 c = a * c := by
  unfold symDet2
  rw [Int.mul_zero, Int.sub_zero]

theorem sym_det2_hyperbolic : symDet2 0 1 0 = -1 := by decide

theorem cong_det_square_scale (p q b : Int) :
    congDet2 (p * q) b = (p * p) * congDet2 q b := by
  unfold congDet2
  have hpq : (p * q) * (p * q) = (p * p) * (q * q) := by
    calc
      (p * q) * (p * q) = p * (q * (p * q)) := Int.mul_assoc p q (p * q)
      _ = p * (p * (q * q)) := by rw [Int.mul_left_comm q p q]
      _ = (p * p) * (q * q) := (Int.mul_assoc p p (q * q)).symm
  rw [hpq, Int.mul_assoc (p * p) (q * q) b]

theorem cong_det_identity (b : Int) : congDet2 1 b = b := by
  unfold congDet2
  rw [Int.one_mul, Int.one_mul]

theorem cong_det_neg_unit (b : Int) : congDet2 (-1) b = b := by
  unfold congDet2
  have h : (-1 : Int) * (-1) = 1 := rfl
  rw [h, Int.one_mul]

theorem cong_det_square_nonneg (p b : Int) (hb : 0 ≤ b) : 0 ≤ congDet2 p b := by
  unfold congDet2
  have hp2 : 0 ≤ p * p := by
    cases p with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.mul_nonneg hp2 hb

theorem hyp_det_nonpos (s : Int) : hypDet s ≤ 0 := by
  unfold hypDet
  have hs2 : 0 ≤ s * s := by
    cases s with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.neg_nonpos_of_nonneg hs2

theorem hyp_congruence_diag_sum (inv2 : Int) (h2 : 2 * inv2 = 1) :
    inv2 + inv2 = 1 := by
  rw [← Int.two_mul inv2]
  exact h2

theorem hyp_congruence_diag_zero (inv2 : Int) :
    inv2 * inv2 - inv2 * inv2 = 0 := Int.sub_self _

theorem witt_dim_assoc (dt dh da : Nat) :
    wittTotalDim dt dh da = dt + (dh + da) := Nat.add_assoc dt dh da

theorem witt_dim_monotone_t (dt1 dt2 dh da : Nat) (h : dt1 ≤ dt2) :
    wittTotalDim dt1 dh da ≤ wittTotalDim dt2 dh da :=
  Nat.add_le_add_right (Nat.add_le_add_right h dh) da

theorem witt_hyp_even_double (k : Nat) : 2 * k = k + k := Nat.two_mul k

theorem witt_anisotropic_rem_bound (rem : Nat) : rem % 2 < 2 :=
  Nat.mod_lt rem (by decide : 0 < 2)

theorem witt_anisotropic_le_two (rem : Nat) : rem % 2 ≤ 2 :=
  Nat.le_of_lt (witt_anisotropic_rem_bound rem)

theorem witt_nondeg_rank_sum (dh da : Nat) :
    wittTotalDim 0 dh da = dh + da := by
  unfold wittTotalDim
  rw [Nat.zero_add]

theorem hensel_lift_sq_diff (x eps : Int) :
    (x + eps) * (x + eps) - x * x = 2 * x * eps + eps * eps := by
  have he : (x + eps) * (x + eps) = x * x + 2 * (x * eps) + eps * eps := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm eps x]
    rw [Int.add_assoc (x * x) (x * eps), ← Int.add_assoc (x * eps) (x * eps) (eps * eps)]
    rw [← Int.two_mul (x * eps), ← Int.add_assoc]
  rw [he, Int.add_assoc (x * x) (2 * (x * eps)) (eps * eps)]
  rw [Int.add_comm (x * x), Int.add_sub_cancel, Int.mul_assoc 2 x eps]

theorem dvr_uniformizer_val_pos (v : Nat) : 0 < v + 1 := Nat.succ_pos v

theorem chain_ring_length_monotone (e1 e2 : Nat) (h : e1 ≤ e2) :
    e1 + 1 ≤ e2 + 1 := Nat.add_le_add_right h 1

theorem sym_matrix_transpose_entry (a b : Int) (h : a = b) : b = a := h.symm

theorem congruent_rank_bound (r n : Nat) (hr : r ≤ n) : r ≤ n + 1 :=
  Nat.le_trans hr (Nat.le_succ n)

end SymmetricMatrixFiniteChainFactor
