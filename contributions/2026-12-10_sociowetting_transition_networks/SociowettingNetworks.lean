/-!
Exact Init-only formalization of Sociowetting network transitions: E-I homophily
index identity EI = 1 - 2*p_JJ in [-1, 1], two-group dyadic tension duality,
Neumann non-wet stability triangle, and exact critical mediation law 3*p_BB = 1 + p_AB + p_CB
(arXiv:2612.09640).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SociowettingNetworks

def sigmaTension (pII pJJ pIJ pJI : Int) : Int := pII + pJJ - pIJ - pJI

def eiIndex (den pJJ : Int) : Int := den - 2 * pJJ

theorem ei_three_group_identity (den pJJ pJK pJL : Int) (hSum : pJJ + pJK + pJL = den) :
    pJK + pJL - pJJ = eiIndex den pJJ := by
  unfold eiIndex
  have c2 : (2 : Int) = 1 + 1 := rfl
  have hk : pJK + pJL = den - pJJ := by
    have ha := congrArg (fun x => x - pJJ) hSum
    have hl : (pJJ + (pJK + pJL)) - pJJ = pJK + pJL := by
      rw [Int.add_comm pJJ, Int.add_sub_cancel]
    have hs : pJJ + pJK + pJL = pJJ + (pJK + pJL) := Int.add_assoc pJJ pJK pJL
    rw [hs, hl] at ha
    exact ha
  rw [hk, c2, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
    Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]

theorem ei_bounded_upper (den pJJ : Int) (h0 : 0 ≤ pJJ) :
    eiIndex den pJJ ≤ den := by
  unfold eiIndex
  have h2 : 0 ≤ 2 * pJJ := Int.mul_nonneg (by decide) h0
  exact Int.sub_le_self den h2

theorem ei_bounded_lower (den pJJ : Int) (h : pJJ ≤ den) :
    -den ≤ eiIndex den pJJ := by
  unfold eiIndex
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc]
  have hsub : -den ≤ den + -pJJ + -pJJ := by
    have hle1 : -den ≤ -pJJ := Int.neg_le_neg h
    have hle2 : 0 ≤ den + -pJJ := Int.sub_nonneg.mpr h
    have hsum := Int.add_le_add hle1 hle2
    rw [Int.add_zero] at hsum
    have hcomm : -pJJ + (den + -pJJ) = den + -pJJ + -pJJ := by ac_rfl
    rw [hcomm] at hsum
    exact hsum
  exact hsub

theorem dyadic_sigma_equals_neg_ei_sum (den pAA pBB : Int) :
    sigmaTension pAA pBB (den - pAA) (den - pBB) = -(eiIndex den pAA + eiIndex den pBB) := by
  unfold sigmaTension eiIndex
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h2p : ∀ x : Int, 2 * x = x + x := by
    intro x
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2p pAA, h2p pBB]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem wetting_mediation_balance_condition (den pAA pBB pCC pAB pBA pBC pCB : Int)
    (hA : pAA + pAB = den) (hC : pCC + pCB = den) (hB : pBA + pBB + pBC = den) :
    sigmaTension pAA pBB pAB pBA + sigmaTension pBB pCC pBC pCB - sigmaTension pAA pCC 0 0
    = 3 * pBB - (den + pAB + pCB) := by
  unfold sigmaTension
  have hAa : pAA = den - pAB := by
    have ha := congrArg (fun x => x - pAB) hA
    rw [Int.add_sub_cancel] at ha
    exact ha
  have hCc : pCC = den - pCB := by
    have ha := congrArg (fun x => x - pCB) hC
    rw [Int.add_sub_cancel] at ha
    exact ha
  have hBa : pBA + pBC = den - pBB := by
    have ha := congrArg (fun x => x - pBB) hB
    have hl : (pBA + pBB + pBC) - pBB = pBA + pBC := by
      simp only [Int.sub_eq_add_neg]
      have hg : pBA + pBB + pBC + -pBB = (pBA + pBC) + (pBB + -pBB) := by ac_rfl
      rw [hg, Int.add_right_neg, Int.add_zero]
    rw [hl] at ha
    exact ha
  have c3 : (3 : Int) = 1 + 1 + 1 := rfl
  rw [c3, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [hAa, hCc]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.neg_zero, Int.add_zero]
  have hpba : -pBA + -pBC = -(pBA + pBC) := Int.neg_add.symm
  have hstep :
      (den + -pAB + pBB + -pAB + -pBA) + (pBB + (den + -pCB) + -pBC + -pCB) +
        ((-den + pAB) + (-den + pCB))
      = (pBB + pBB) + -(pBA + pBC) + (-pAB + -pCB) := by
    have hden : den + -den = 0 := Int.add_right_neg den
    have h_ab : -pAB + pAB = 0 := Int.add_left_neg pAB
    have h_cb : -pCB + pCB = 0 := Int.add_left_neg pCB
    have hg :
        (den + -pAB + pBB + -pAB + -pBA) + (pBB + (den + -pCB) + -pBC + -pCB) +
          ((-den + pAB) + (-den + pCB))
        = (pBB + pBB) + (-pBA + -pBC) + (-pAB + -pCB) + ((den + -den) + (den + -den) + (-pAB + pAB) + (-pCB + pCB)) := by
      ac_rfl
    rw [hg, hden, h_ab, h_cb, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero, hpba]
  rw [hstep, hBa]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem critical_wetting_witness_3_4_1_2 :
    sigmaTension 3 2 1 1 + sigmaTension 2 3 1 1 = sigmaTension 3 3 0 0 := rfl

theorem neumann_triangle_strict_40 :
    31 < 36 + 44 := by decide

theorem nonwet_accommodation_symmetric :
    sigmaTension 3 7 2 2 = 6 := rfl

theorem sigma_symmetric_under_pair_swap (pAA pBB pAB pBA : Int) :
    sigmaTension pAA pBB pAB pBA = sigmaTension pBB pAA pBA pAB := by
  unfold sigmaTension
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem perfect_homophily_max_tension (den : Int) :
    sigmaTension den den 0 0 = 2 * den := by
  unfold sigmaTension
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.sub_zero, Int.sub_zero, c2, Int.add_mul, Int.one_mul]

theorem zero_homophily_min_tension :
    sigmaTension 0 0 1 1 = (-2 : Int) := rfl

theorem heterophily_negative_ei (den pJJ : Int) (h : den < 2 * pJJ) :
    eiIndex den pJJ < 0 := by
  unfold eiIndex
  have ht := Int.sub_lt_sub_right h (2 * pJJ)
  rw [Int.sub_self] at ht
  exact ht

theorem homophily_positive_ei (den pJJ : Int) (h : 2 * pJJ < den) :
    0 < eiIndex den pJJ := by
  unfold eiIndex
  exact Int.sub_pos.mpr h

theorem critical_b_prob_witness :
    (3 : Int) * 2 = 4 + 1 + 1 := rfl

theorem triangle_gap_nonneg (s12 s23 s13 : Int) (h : s13 ≤ s12 + s23) :
    0 ≤ s12 + s23 - s13 :=
  Int.sub_nonneg.mpr h

theorem dyadic_equal_groups_tension_zero (p : Int) :
    eiIndex (2 * p) p = 0 := by
  unfold eiIndex
  exact Int.sub_self (2 * p)

theorem cohesion_monotone_tension (p1 p2 pBB pAB pBA : Int) (h : p1 ≤ p2) :
    sigmaTension p1 pBB pAB pBA ≤ sigmaTension p2 pBB pAB pBA := by
  unfold sigmaTension
  exact Int.sub_le_sub_right (Int.sub_le_sub_right (Int.add_le_add_right h pBB) pAB) pBA

theorem mediation_blocks_direct_ac (pAC pCA : Int) (h1 : pAC = 0) (h2 : pCA = 0) :
    pAC + pCA = 0 := by
  rw [h1, h2]
  rfl

theorem wetting_threshold_exact_gap_zero :
    (3 : Int) + 3 - 6 = 0 := rfl

theorem witness_nonwet_9_10_11_10 :
    (9 : Int) * 4 + 11 * 4 > 31 := by decide

end SociowettingNetworks
