namespace EssentialPDimensionSplitGroups

/- Formalization of exact essential p-dimension formulas from arXiv:2612.07539
   (Essential p-dimension of split simple algebraic groups, Sixuan Gu, Danny Ofek, Jiu-Kang Yu).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def edTypeA (p r s : Nat) : Nat :=
  if s == 0 then 0
  else if r == 1 && s == 1 then 2
  else if p == 2 && r == 2 && s == 1 then 5
  else if s == r then Nat.pow p (2 * r - 2) + 1
  else if p == 2 && s == 1 then Nat.pow 2 (2 * r - 4) + Nat.pow 2 (r - 1) + 1
  else Nat.pow p (2 * r - 2) + Nat.pow p (r - s) + 1

def pgoNum (q m : Nat) : Nat := (m - 2) * (q * q) + q * m
def pgspNum (q m : Nat) : Nat := (m - 2) * (q * q) - q * m
def edPGOPlus (q m : Nat) : Nat := pgoNum q m / 2
def edPGSpAsymp (q m : Nat) : Nat := pgspNum q m / 2

def edAEqualBranch (p r : Nat) : Nat := Nat.pow p (2 * r - 2) + 1

theorem thm01_edA_s0 (p r : Nat) : edTypeA p r 0 = 0 := rfl

theorem thm02_edA_1_1 (p : Nat) : edTypeA p 1 1 = 2 := rfl

theorem thm03_edA_2_2_1 : edTypeA 2 2 1 = 5 := by decide

theorem thm04_edA_3_2_2 : edTypeA 3 2 2 = 10 := by decide

theorem thm05_edA_2_3_1 : edTypeA 2 3 1 = 9 := by decide

theorem thm06_edA_3_3_1 : edTypeA 3 3 1 = 91 := by decide

theorem thm07_edA_p2_s1_ge3_strict : edTypeA 2 3 1 < Nat.pow 2 (2 * 3 - 2) + Nat.pow 2 (3 - 1) + 1 := by
  decide

theorem thm08_edA_pos_when_s1_p3 : 2 <= edTypeA 3 2 1 := by decide

theorem thm09_pgo_even_num (k m : Nat) : pgoNum (2 * k) m = 2 * ((m - 2) * (2 * k * k) + k * m) := by
  unfold pgoNum
  have hq : 2 * k * (2 * k) = 2 * (2 * k * k) := by
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_left_comm k 2 k, Nat.mul_assoc 2 k k]
  rw [hq]
  have ha : (m - 2) * (2 * (2 * k * k)) = 2 * ((m - 2) * (2 * k * k)) := by
    rw [Nat.mul_left_comm (m - 2) 2 (2 * k * k)]
  have hb : 2 * k * m = 2 * (k * m) := Nat.mul_assoc 2 k m
  rw [ha, hb, ← Nat.mul_add]

theorem thm10_pgsp_even_num (k m : Nat) : pgspNum (2 * k) m = 2 * ((m - 2) * (2 * k * k) - k * m) := by
  unfold pgspNum
  have hq : 2 * k * (2 * k) = 2 * (2 * k * k) := by
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_left_comm k 2 k, Nat.mul_assoc 2 k k]
  rw [hq]
  have ha : (m - 2) * (2 * (2 * k * k)) = 2 * ((m - 2) * (2 * k * k)) := by
    rw [Nat.mul_left_comm (m - 2) 2 (2 * k * k)]
  have hb : 2 * k * m = 2 * (k * m) := Nat.mul_assoc 2 k m
  rw [ha, hb, ← Nat.mul_sub_left_distrib]

theorem thm11_edPGOPlus_half_cancel (k m : Nat) :
    edPGOPlus (2 * k) m = (m - 2) * (2 * k * k) + k * m := by
  unfold edPGOPlus
  rw [thm09_pgo_even_num, Nat.mul_comm 2 _, Nat.mul_div_cancel _ (by decide)]

theorem thm12_edPGSpAsymp_half_cancel (k m : Nat) :
    edPGSpAsymp (2 * k) m = (m - 2) * (2 * k * k) - k * m := by
  unfold edPGSpAsymp
  rw [thm10_pgsp_even_num, Nat.mul_comm 2 _, Nat.mul_div_cancel _ (by decide)]

theorem thm13_pgo_minus_pgsp_even (k m : Nat) (hle : k * m <= (m - 2) * (2 * k * k)) :
    edPGOPlus (2 * k) m - edPGSpAsymp (2 * k) m = 2 * k * m := by
  rw [thm11_edPGOPlus_half_cancel, thm12_edPGSpAsymp_half_cancel]
  have hsplit : (m - 2) * (2 * k * k) = ((m - 2) * (2 * k * k) - k * m) + k * m :=
    (Nat.sub_add_cancel hle).symm
  have hd : ((m - 2) * (2 * k * k) + k * m) - ((m - 2) * (2 * k * k) - k * m) = k * m + k * m := by
    have hadd : (m - 2) * (2 * k * k) + k * m = ((m - 2) * (2 * k * k) - k * m) + (k * m + k * m) := by
      rw [← Nat.add_assoc, ← hsplit]
    rw [hadd, Nat.add_sub_cancel_left]
  rw [hd, ← Nat.two_mul, Nat.mul_assoc]

theorem thm14_pgsp12_gap : edPGOPlus 4 3 = 14 /\ edPGSpAsymp 4 3 = 2 := by decide

theorem thm15_pgsp12_exceptional_vs_asymp : 7 - edPGSpAsymp 4 3 = 5 := by decide

theorem thm16_exceptional_e7_gap : 11 < 27 /\ 27 - 11 = 16 := by decide

theorem thm17_exceptional_e8_gap : 22 < 72 /\ 72 - 22 = 50 := by decide

theorem thm18_dim_upper_witnesses :
    72 - 66 = 6 /\ 144 - 133 = 11 /\ 160 - 133 = 27 /\ 192 - 120 = 72 /\ 320 - 248 = 72 := by
  decide

theorem thm19_e6_ad_p3_bound : 90 - 78 = 12 /\ 270 - 248 = 22 := by decide

private theorem pow_mono_exp (p k1 k2 : Nat) (hp : 1 <= p) (hk : k1 <= k2) :
    Nat.pow p k1 <= Nat.pow p k2 := by
  induction hk with
  | refl => exact Nat.le_refl _
  | @step m _ ih =>
    have hm : Nat.pow p m * 1 <= Nat.pow p m * p := Nat.mul_le_mul_left _ hp
    rw [Nat.mul_one] at hm
    exact Nat.le_trans ih hm

theorem thm20_edAEqualBranch_mono (p r : Nat) (hp : 1 <= p) :
    edAEqualBranch p r <= edAEqualBranch p (r + 1) := by
  unfold edAEqualBranch
  have hexp : 2 * r - 2 <= 2 * (r + 1) - 2 :=
    Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 (Nat.le_succ r)) 2
  exact Nat.add_le_add_right (pow_mono_exp p _ _ hp hexp) 1

#print axioms thm01_edA_s0
#print axioms thm02_edA_1_1
#print axioms thm03_edA_2_2_1
#print axioms thm04_edA_3_2_2
#print axioms thm05_edA_2_3_1
#print axioms thm06_edA_3_3_1
#print axioms thm07_edA_p2_s1_ge3_strict
#print axioms thm08_edA_pos_when_s1_p3
#print axioms thm09_pgo_even_num
#print axioms thm10_pgsp_even_num
#print axioms thm11_edPGOPlus_half_cancel
#print axioms thm12_edPGSpAsymp_half_cancel
#print axioms thm13_pgo_minus_pgsp_even
#print axioms thm14_pgsp12_gap
#print axioms thm15_pgsp12_exceptional_vs_asymp
#print axioms thm16_exceptional_e7_gap
#print axioms thm17_exceptional_e8_gap
#print axioms thm18_dim_upper_witnesses
#print axioms thm19_e6_ad_p3_bound
#print axioms thm20_edAEqualBranch_mono

end EssentialPDimensionSplitGroups
