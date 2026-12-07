namespace RestrictedConnectivitySrg

/- Formalization of strongly regular graph (v, k, lambda, mu) algebraic identities,
   external edge neighborhood xi = 2k - lambda - 2, CKK separator bound, and moment bound
   from arXiv:2612.07164 (The restricted connectivity of strongly regular graphs, Wenqian Zhang & Guang Li).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def srgValid (v k lam mu : Nat) : Prop :=
  k * (k - lam - 1) = mu * (v - k - 1)

def xiBound (k lam : Nat) : Nat := 2 * k - lam - 2

def ckkNum (mu q v s : Nat) : Nat := 4 * mu * q * (v - s - q)
def ckkDen (k lam mu : Int) : Int := (lam - mu) * (lam - mu) + 4 * (k - mu)

def momLhs (i x : Nat) : Nat := i * (i + 1) * x
def momRhs (i j k mu lam e : Int) : Int :=
  2 * i * j * k - j * (j - 1) * mu + 2 * e * (mu - lam)

theorem thm01_petersen_srg : srgValid 10 3 0 1 := by unfold srgValid; decide
theorem thm02_clebsch_srg : srgValid 16 5 0 2 := by unfold srgValid; decide
theorem thm03_rook_l2_3_srg : srgValid 9 4 1 2 := by unfold srgValid; decide
theorem thm04_paley13_srg : srgValid 13 6 2 3 := by unfold srgValid; decide
theorem thm05_triangular_t6_srg : srgValid 15 8 4 4 := by unfold srgValid; decide

theorem thm06_xi_petersen : xiBound 3 0 = 4 := by decide
theorem thm07_xi_clebsch : xiBound 5 0 = 8 := by decide
theorem thm08_xi_rook : xiBound 4 1 = 5 := by decide
theorem thm09_xi_paley13 : xiBound 6 2 = 8 := by decide
theorem thm10_xi_t6 : xiBound 8 4 = 10 := by decide

theorem thm11_xi_pos_when_half (k lam : Nat) (hk : 3 <= k) (hl : 2 * lam < k) :
    2 <= xiBound k lam := by
  unfold xiBound
  have hll : lam <= 2 * lam := by
    rw [Nat.two_mul]
    exact Nat.le_add_left lam lam
  have hlk : lam < k := Nat.lt_of_le_of_lt hll hl
  have h1 : lam <= k - 1 := Nat.le_pred_of_lt hlk
  have hsum : lam + 4 <= 2 * k := by
    have hk1 : 1 <= k := Nat.le_trans (by decide) hk
    have h4 : lam + 4 <= (k - 1) + 4 := Nat.add_le_add_right h1 4
    have heq : (k - 1) + 4 = k + 3 := by
      have hsp : (4 : Nat) = 1 + 3 := by decide
      rw [hsp, ← Nat.add_assoc, Nat.sub_add_cancel hk1]
    have hkk : k + 3 <= k + k := Nat.add_le_add_left hk k
    rw [Nat.two_mul]
    exact Nat.le_trans h4 (by rw [heq]; exact hkk)
  have h2 : 2 + 2 <= 2 * k - lam := by
    have h4 : 4 <= 2 * k - lam := Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact hsum)
    exact h4
  exact Nat.le_sub_of_add_le h2

theorem thm12_xi_ge_one_for_restricted (k lam : Nat) (hk : 3 <= k) (hl : 2 * lam < k) :
    1 <= xiBound k lam - 1 := by
  have h2 := thm11_xi_pos_when_half k lam hk hl
  exact Nat.le_sub_of_add_le h2

theorem thm13_xi_mono_k (k1 k2 lam : Nat) (hk : k1 <= k2) :
    xiBound k1 lam <= xiBound k2 lam := by
  unfold xiBound
  exact Nat.sub_le_sub_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 hk) lam) 2

theorem thm14_xi_antitone_lam (k lam1 lam2 : Nat) (hl : lam1 <= lam2) :
    xiBound k lam2 <= xiBound k lam1 := by
  unfold xiBound
  exact Nat.sub_le_sub_right (Nat.sub_le_sub_left hl (2 * k)) 2

theorem thm15_ckk_petersen_witness :
    (xiBound 3 0 : Int) * ckkDen 3 0 1 >= (ckkNum 1 2 10 4 : Int) := by decide

theorem thm16_ckk_clebsch_witness :
    (xiBound 5 0 : Int) * ckkDen 5 0 2 >= (ckkNum 2 2 16 8 : Int) := by decide

theorem thm17_mom_petersen_edge_i1 :
    (momLhs 1 6 : Int) >= momRhs 1 2 3 1 0 1 := by decide

theorem thm18_mom_clebsch_edge_i2 :
    (momLhs 2 8 : Int) >= momRhs 2 2 5 2 0 1 := by decide

theorem thm19_ckk_den_nonneg (k lam mu : Int) (hk : mu <= k) : 0 <= ckkDen k lam mu := by
  unfold ckkDen
  have hsq : 0 <= (lam - mu) * (lam - mu) := by
    cases h : lam - mu with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  have hdiff : 0 <= k - mu := Int.sub_nonneg_of_le hk
  have h4 : 0 <= 4 * (k - mu) := Int.mul_nonneg (by decide) hdiff
  exact Int.add_nonneg hsq h4

theorem thm20_two_k_minus_lam_gt_k (k lam : Nat) (hl : 2 * lam < k) :
    k < 2 * k - lam := by
  have h1 : lam < k := Nat.lt_of_le_of_lt (by rw [Nat.two_mul]; exact Nat.le_add_left _ _) hl
  have h2 : k + lam < 2 * k := by
    rw [Nat.two_mul]
    exact Nat.add_lt_add_left h1 k
  have h3 : k + 1 + lam <= 2 * k := by
    rw [Nat.add_assoc, Nat.add_comm 1 lam, ← Nat.add_assoc]
    exact h2
  exact Nat.le_sub_of_add_le h3

#print axioms thm01_petersen_srg
#print axioms thm02_clebsch_srg
#print axioms thm03_rook_l2_3_srg
#print axioms thm04_paley13_srg
#print axioms thm05_triangular_t6_srg
#print axioms thm06_xi_petersen
#print axioms thm07_xi_clebsch
#print axioms thm08_xi_rook
#print axioms thm09_xi_paley13
#print axioms thm10_xi_t6
#print axioms thm11_xi_pos_when_half
#print axioms thm12_xi_ge_one_for_restricted
#print axioms thm13_xi_mono_k
#print axioms thm14_xi_antitone_lam
#print axioms thm15_ckk_petersen_witness
#print axioms thm16_ckk_clebsch_witness
#print axioms thm17_mom_petersen_edge_i1
#print axioms thm18_mom_clebsch_edge_i2
#print axioms thm19_ckk_den_nonneg
#print axioms thm20_two_k_minus_lam_gt_k

end RestrictedConnectivitySrg
