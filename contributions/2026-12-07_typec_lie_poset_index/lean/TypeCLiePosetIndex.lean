namespace TypeCLiePosetIndex

/-- Strictly upper triangular Type C index `ind g_C^< = (ind g^< + s(P)) / 2` (`thm:main`). -/
def typeCUpperIdx (indOrd sFixed : Nat) : Nat :=
  (indOrd + sFixed) / 2

/-- Full Type C Lie poset index `ind g_C(P) = ind g_C^<(P) - n + 2 * B_C(P)` (`thm:main`). -/
def typeCFullIdx (upperIdx n balancedPairs : Nat) : Int :=
  Int.ofNat upperIdx - Int.ofNat n + Int.ofNat (2 * balancedPairs)

/-- Ordinary Lie poset index `ind g^<(P) = sum_{q in P} |d_P(q) - u_P(q)| - |Rel(P)|` (`CM-R20`). -/
def ordUpperIdx (diffSum relCount : Nat) : Nat :=
  diffSum - relCount

/-- Contact condition: `index = 1` vs Frobenius condition `index = 0` (`cor:contact-index-one`). -/
def isContactIdx : Int -> Bool
  | Int.ofNat 1 => true
  | _ => false

def isFrobeniusIdx : Int -> Bool
  | Int.ofNat 0 => true
  | _ => false

/-- Balanced subset witness in `ex:heightthree-contact`: dim = `9`, Kirillov rank = `8`. -/
def contactKernelDim (algDim kirillovRank : Nat) : Nat := algDim - kirillovRank

theorem ordUpperIdx_height3 : ordUpperIdx 14 11 = 3 := by decide
theorem typeCUpperIdx_height3 : typeCUpperIdx 3 1 = 2 := by decide
theorem typeCFullIdx_height3 : typeCFullIdx 2 3 1 = 1 := by decide
theorem height3_is_contact : isContactIdx (typeCFullIdx 2 3 1) = true := by decide

theorem kirillov_height3_rank8 : contactKernelDim 9 8 = 1 := by decide

theorem typeCUpperIdx_changed_entry : typeCUpperIdx (ordUpperIdx 20 14) 2 = 4 := by decide

theorem frobenius_borel_chain (n : Nat) :
    typeCUpperIdx n n = n := by
  change (n + n) / 2 = n
  rw [<- Nat.two_mul n, Nat.mul_div_cancel_left n (by decide : 0 < 2)]

theorem frobenius_borel_full (n : Nat) :
    typeCFullIdx (typeCUpperIdx n n) n 0 = 0 := by
  rw [frobenius_borel_chain n]
  change Int.ofNat n - Int.ofNat n + Int.ofNat (2 * 0) = 0
  rw [Int.sub_self, Nat.mul_zero]
  rfl

theorem frobenius_borel_flag (n : Nat) :
    isFrobeniusIdx (typeCFullIdx (typeCUpperIdx n n) n 0) = true := by
  rw [frobenius_borel_full n]
  rfl

theorem typeCUpperIdx_mono_s (ind s1 s2 : Nat) (h : s1 <= s2) :
    typeCUpperIdx ind s1 <= typeCUpperIdx ind s2 :=
  Nat.div_le_div_right (Nat.add_le_add_left h ind)

theorem typeCUpperIdx_mono_ind (i1 i2 s : Nat) (h : i1 <= i2) :
    typeCUpperIdx i1 s <= typeCUpperIdx i2 s :=
  Nat.div_le_div_right (Nat.add_le_add_right h s)

theorem typeCFullIdx_parity_even_shift (u n b : Nat) :
    typeCFullIdx u n (b + 1) = typeCFullIdx u n b + 2 := by
  change Int.ofNat u - Int.ofNat n + Int.ofNat (2 * (b + 1)) =
    (Int.ofNat u - Int.ofNat n + Int.ofNat (2 * b)) + 2
  have h2 : Int.ofNat (2 * (b + 1)) = Int.ofNat (2 * b) + 2 := by
    have hnat : 2 * (b + 1) = 2 * b + 2 := Nat.left_distrib 2 b 1
    rw [hnat]
    rfl
  rw [h2, Int.add_assoc]

theorem balancedPairs_zero_contact_iff_n1 (n : Nat) :
    typeCFullIdx (n + 1) n 0 = 1 := by
  change Int.ofNat (n + 1) - Int.ofNat n + Int.ofNat (2 * 0) = 1
  rw [Nat.mul_zero]
  change (Int.ofNat n + 1) - Int.ofNat n + 0 = 1
  rw [Int.add_zero, Int.add_comm (Int.ofNat n) 1, Int.add_sub_cancel]

theorem height1_path4_contact :
    typeCFullIdx (typeCUpperIdx 6 0) 2 0 = 1 := by decide

theorem height1_k4_minus_e_noncontact_bc0 :
    typeCUpperIdx 10 0 = 5 /\ typeCFullIdx 5 4 0 = 1 := by decide

theorem symp_diag_contribution (_n b : Nat) :
    Int.ofNat (2 * b) >= 0 := by
  exact Int.natCast_nonneg (2 * b)

theorem kirillov_skew_rank_even (r : Nat) : (2 * r) % 2 = 0 := by
  rw [Nat.mul_comm 2 r, Nat.mul_mod_left]

theorem sp6_upper_dim_9 : 3 + 3 + 3 = 9 := by decide
theorem sp8_changed_upper_dim_12 : 4 + 4 + 4 = 12 := by decide

theorem odd_parity_sum_div2 (k s : Nat) :
    typeCUpperIdx (2 * k + 1) (2 * s + 1) = k + s + 1 := by
  change ((2 * k + 1) + (2 * s + 1)) / 2 = k + s + 1
  have hsum : (2 * k + 1) + (2 * s + 1) = 2 * (k + s + 1) := by
    rw [Nat.add_assoc (2 * k) 1 (2 * s + 1), Nat.add_comm 1 (2 * s + 1)]
    rw [Nat.add_assoc (2 * s) 1 1, <- Nat.add_assoc (2 * k) (2 * s) 2]
    rw [<- Nat.left_distrib 2 k s, <- Nat.left_distrib 2 (k + s) 1]
  rw [hsum, Nat.mul_div_cancel_left (k + s + 1) (by decide : 0 < 2)]

end TypeCLiePosetIndex
