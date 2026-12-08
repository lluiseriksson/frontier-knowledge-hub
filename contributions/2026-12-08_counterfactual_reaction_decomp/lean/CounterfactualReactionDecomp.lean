/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11367
  Donaghy — Counterfactual Direct vs. Reaction Effect & Kendall Tau Bounds
  (20 theorems, Init-only).
-/

namespace CounterfactualReactionDecomp

def totalEff (fb nb : Int) : Int := fb - nb

def directEff (zb nb : Int) : Int := zb - nb

def reactEff (fb zb nb : Int) : Int := totalEff fb nb - directEff zb nb

def tauNum (nc nd : Int) : Int := nc - nd

def tauDen2 (nc nd t1 t2 : Int) : Int := (nc + nd + t1) * (nc + nd + t2)

theorem reactEff_independent_null (fb zb nb : Int) :
    reactEff fb zb nb = fb - zb := by
  unfold reactEff totalEff directEff
  rw [@Int.sub_eq_add_neg (fb - nb) (zb - nb), @Int.neg_sub zb nb]
  rw [@Int.sub_eq_add_neg fb nb, @Int.sub_eq_add_neg nb zb, @Int.sub_eq_add_neg fb zb]
  rw [Int.add_assoc fb (-nb) (nb + -zb), <- Int.add_assoc (-nb) nb (-zb), Int.add_left_neg, Int.zero_add]

theorem decomp_sum (fb zb nb : Int) :
    directEff zb nb + reactEff fb zb nb = totalEff fb nb := by
  rw [reactEff_independent_null]
  unfold directEff totalEff
  rw [@Int.sub_eq_add_neg zb nb, @Int.sub_eq_add_neg fb zb, @Int.sub_eq_add_neg fb nb]
  rw [Int.add_comm (zb + -nb) (fb + -zb)]
  rw [Int.add_assoc fb (-zb) (zb + -nb), <- Int.add_assoc (-zb) zb (-nb), Int.add_left_neg, Int.zero_add]

theorem reactEff_zero_nonreactive (fb nb : Int) : reactEff fb fb nb = 0 := by
  rw [reactEff_independent_null, Int.sub_self]

theorem directEff_zero_null (nb : Int) : directEff nb nb = 0 := Int.sub_self nb

theorem totalEff_eq_react_when_no_direct (fb nb : Int) :
    reactEff fb nb nb = totalEff fb nb := by
  rw [reactEff_independent_null]
  rfl

theorem reactEff_nonneg {fb zb nb : Int} (h : zb <= fb) : 0 <= reactEff fb zb nb := by
  rw [reactEff_independent_null]
  exact Int.sub_nonneg_of_le h

theorem reactEff_mono_fb {f1 f2 zb nb : Int} (h : f1 <= f2) :
    reactEff f1 zb nb <= reactEff f2 zb nb := by
  rw [reactEff_independent_null, reactEff_independent_null]
  exact Int.sub_le_sub_right h zb

theorem reactEff_anti_zb {fb z1 z2 nb : Int} (h : z1 <= z2) :
    reactEff fb z2 nb <= reactEff fb z1 nb := by
  rw [reactEff_independent_null, reactEff_independent_null]
  exact Int.sub_le_sub_left h fb

theorem tauNum_sq_le_sum_sq {nc nd : Int} (hc : 0 <= nc) (hd : 0 <= nd) :
    tauNum nc nd * tauNum nc nd <= (nc + nd) * (nc + nd) := by
  unfold tauNum
  have h4 : 0 <= 4 * (nc * nd) :=
    Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 4)) (Int.mul_nonneg hc hd)
  have hid : (nc + nd) * (nc + nd) - (nc - nd) * (nc - nd) = 4 * (nc * nd) := by
    have hp : (nc + nd) * (nc + nd) = (nc * nc + nd * nd) + 2 * (nc * nd) := by
      rw [Int.add_mul nc nd (nc + nd), Int.mul_add nc nc nd, Int.mul_add nd nc nd, Int.mul_comm nd nc]
      rw [Int.add_assoc (nc * nc) (nc * nd) (nc * nd + nd * nd), <- Int.add_assoc (nc * nd) (nc * nd) (nd * nd), <- Int.two_mul (nc * nd)]
      rw [<- Int.add_assoc (nc * nc) (2 * (nc * nd)) (nd * nd), Int.add_assoc (nc * nc) (2 * (nc * nd)) (nd * nd)]
      rw [Int.add_comm (2 * (nc * nd)) (nd * nd), <- Int.add_assoc (nc * nc) (nd * nd) (2 * (nc * nd))]
    have hm : (nc - nd) * (nc - nd) = (nc * nc + nd * nd) + -(2 * (nc * nd)) := by
      rw [Int.sub_mul nc nd (nc - nd), Int.mul_sub nc nc nd, Int.mul_sub nd nc nd, Int.mul_comm nd nc]
      rw [@Int.sub_eq_add_neg (nc * nc - nc * nd) (nc * nd - nd * nd), @Int.neg_sub (nc * nd) (nd * nd)]
      rw [@Int.sub_eq_add_neg (nc * nc) (nc * nd), @Int.sub_eq_add_neg (nd * nd) (nc * nd)]
      rw [Int.add_assoc (nc * nc) (-(nc * nd)) (nd * nd + -(nc * nd))]
      rw [Int.add_comm (-(nc * nd)) (nd * nd + -(nc * nd)), Int.add_assoc (nd * nd) (-(nc * nd)) (-(nc * nd))]
      rw [<- Int.add_assoc (nc * nc) (nd * nd) (-(nc * nd) + -(nc * nd))]
      rw [<- @Int.neg_add (nc * nd) (nc * nd), <- Int.two_mul (nc * nd)]
    rw [hp, hm, @Int.sub_eq_add_neg ((nc * nc + nd * nd) + 2 * (nc * nd)) ((nc * nc + nd * nd) + -(2 * (nc * nd)))]
    rw [@Int.neg_add (nc * nc + nd * nd) (-(2 * (nc * nd))), Int.neg_neg]
    rw [Int.add_assoc (nc * nc + nd * nd) (2 * (nc * nd)) (-(nc * nc + nd * nd) + 2 * (nc * nd))]
    rw [Int.add_comm (2 * (nc * nd)) (-(nc * nc + nd * nd) + 2 * (nc * nd))]
    rw [Int.add_assoc (-(nc * nc + nd * nd)) (2 * (nc * nd)) (2 * (nc * nd))]
    rw [<- Int.add_assoc (nc * nc + nd * nd) (-(nc * nc + nd * nd)) (2 * (nc * nd) + 2 * (nc * nd)), Int.add_right_neg, Int.zero_add]
    rw [<- Int.two_mul (2 * (nc * nd)), <- Int.mul_assoc 2 2 (nc * nd)]
    rfl
  have hnn : 0 <= (nc + nd) * (nc + nd) - (nc - nd) * (nc - nd) := by
    rw [hid]
    exact h4
  exact Int.le_of_sub_nonneg hnn

theorem tauNum_zero (n : Int) : tauNum n n = 0 := Int.sub_self n

theorem tauNum_antisymm (a b : Int) : tauNum a b = -(tauNum b a) := by
  unfold tauNum
  exact (Int.neg_sub b a).symm

theorem tauDen2_nonneg {nc nd t1 t2 : Int}
    (hc : 0 <= nc) (hd : 0 <= nd) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= tauDen2 nc nd t1 t2 :=
  Int.mul_nonneg (Int.add_nonneg (Int.add_nonneg hc hd) h1) (Int.add_nonneg (Int.add_nonneg hc hd) h2)

theorem tauDen2_zero_ties (nc nd : Int) : tauDen2 nc nd 0 0 = (nc + nd) * (nc + nd) := by
  unfold tauDen2
  rw [Int.add_zero]

theorem tauDen2_mono_ties {nc nd a1 b1 a2 b2 : Int}
    (h0 : 0 <= nc + nd) (hb0 : 0 <= b1) (h1a : 0 <= a1) (ha : a1 <= a2) (hb : b1 <= b2) :
    tauDen2 nc nd a1 b1 <= tauDen2 nc nd a2 b2 :=
  Int.mul_le_mul (Int.add_le_add_left ha (nc + nd)) (Int.add_le_add_left hb (nc + nd))
    (Int.add_nonneg h0 hb0) (Int.add_nonneg h0 (Int.le_trans h1a ha))

theorem tauDen2_comm (nc nd t1 t2 : Int) : tauDen2 nc nd t1 t2 = tauDen2 nc nd t2 t1 :=
  Int.mul_comm _ _

theorem tauNum_mono_nc {a b nd : Int} (h : a <= b) : tauNum a nd <= tauNum b nd :=
  Int.sub_le_sub_right h nd

theorem totalEff_sample : totalEff 12 3 = 9 := rfl

theorem directEff_sample : directEff 7 3 = 4 := rfl

theorem reactEff_sample : reactEff 12 7 3 = 5 := rfl

theorem tauNum_sample : tauNum 18 2 = 16 := rfl

end CounterfactualReactionDecomp
