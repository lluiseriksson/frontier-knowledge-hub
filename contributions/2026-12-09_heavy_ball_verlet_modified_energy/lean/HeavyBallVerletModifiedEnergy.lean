namespace HeavyBallVerletModifiedEnergy

def hamTotalScaled (pSq twoU : Int) : Int := 4 * pSq + 4 * twoU
def verletShadowScaled (pSq twoU hSq gradSq : Int) : Int :=
  4 * pSq + 4 * twoU - hSq * gradSq
def shadowCoerciveScaled (pSq twoU hSq : Int) : Int :=
  4 * pSq + (4 - hSq) * twoU
def sympShadowScaled (p q h : Int) : Int :=
  4 * (p * p) + (4 - h * h) * (q * q)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_verlet_shadow_le_hamiltonian (pSq twoU hSq gradSq : Int)
    (hh : 0 ≤ hSq) (hg : 0 ≤ gradSq) :
    verletShadowScaled pSq twoU hSq gradSq ≤ hamTotalScaled pSq twoU := by
  dsimp [verletShadowScaled, hamTotalScaled]
  have ha := Int.sub_le_sub_left (Int.mul_nonneg hh hg) (4 * pSq + 4 * twoU)
  rw [Int.sub_zero] at ha
  exact ha

theorem thm02_verlet_shadow_coercive_lower (pSq twoU hSq gradSq : Int)
    (hh : 0 ≤ hSq) (hbound : gradSq ≤ twoU) :
    shadowCoerciveScaled pSq twoU hSq ≤ verletShadowScaled pSq twoU hSq gradSq := by
  dsimp [shadowCoerciveScaled, verletShadowScaled]
  rw [Int.sub_mul]
  have s1 : (4 * twoU - hSq * twoU) = 4 * twoU + -(hSq * twoU) := Int.sub_eq_add_neg
  have s2 : 4 * pSq + 4 * twoU - hSq * gradSq = 4 * pSq + 4 * twoU + -(hSq * gradSq) := Int.sub_eq_add_neg
  rw [s1, ← Int.add_assoc (4 * pSq) (4 * twoU) (-(hSq * twoU)), ← Int.sub_eq_add_neg, s2]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hbound hh) (4 * pSq + 4 * twoU)

theorem thm03_coercive_nonneg_window (pSq twoU hSq : Int)
    (hp : 0 ≤ pSq) (hu : 0 ≤ twoU) (hw : hSq ≤ 4) :
    0 ≤ shadowCoerciveScaled pSq twoU hSq := by
  dsimp [shadowCoerciveScaled]
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) hp)
    (Int.mul_nonneg (Int.sub_nonneg.mpr hw) hu)

theorem thm04_verlet_shadow_nonneg_in_window (pSq twoU hSq gradSq : Int)
    (hp : 0 ≤ pSq) (hu : 0 ≤ twoU) (hh : 0 ≤ hSq) (hw : hSq ≤ 4) (hb : gradSq ≤ twoU) :
    0 ≤ verletShadowScaled pSq twoU hSq gradSq :=
  Int.le_trans (thm03_coercive_nonneg_window pSq twoU hSq hp hu hw)
    (thm02_verlet_shadow_coercive_lower pSq twoU hSq gradSq hh hb)

theorem thm05_coercive_ge_scaled_ham (pSq twoU hSq : Int)
    (hp : 0 ≤ pSq) (hh : 0 ≤ hSq) :
    (4 - hSq) * (pSq + twoU) ≤ shadowCoerciveScaled pSq twoU hSq := by
  dsimp [shadowCoerciveScaled]
  rw [Int.mul_add (4 - hSq) pSq twoU]
  have h1 : 4 - hSq ≤ 4 := by
    have ha := Int.sub_le_sub_left hh 4
    rw [Int.sub_zero] at ha
    exact ha
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right h1 hp) ((4 - hSq) * twoU)

theorem thm06_symp_shadow_exact_equality (p q h : Int) :
    sympShadowScaled p q h = shadowCoerciveScaled (p * p) (q * q) (h * h) := by
  dsimp [sympShadowScaled, shadowCoerciveScaled]

theorem thm07_symp_shadow_step_zero_h (p q : Int) :
    sympShadowScaled p q 0 = 4 * (p * p) + 4 * (q * q) := by
  dsimp [sympShadowScaled]

theorem thm08_symp_shadow_at_stability_edge (p q : Int) :
    sympShadowScaled p q 2 = 4 * (p * p) := by
  dsimp [sympShadowScaled]
  rw [Int.zero_mul, Int.add_zero]

theorem thm09_ham_total_nonneg (hp : 0 ≤ pSq) (hu : 0 ≤ twoU) :
    0 ≤ hamTotalScaled pSq twoU := by
  dsimp [hamTotalScaled]
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) hp)
    (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) hu)

theorem thm10_symp_shadow_even_in_pq (p q h : Int) :
    sympShadowScaled (-p) (-q) h = sympShadowScaled p q h := by
  dsimp [sympShadowScaled]
  have hp : (-p) * (-p) = p * p := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hq : (-q) * (-q) = q * q := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hp, hq]

theorem thm11_symp_shadow_even_in_h (p q h : Int) :
    sympShadowScaled p q (-h) = sympShadowScaled p q h := by
  dsimp [sympShadowScaled]
  have hh : (-h) * (-h) = h * h := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hh]

theorem thm12_stability_window_nonneg (h : Int) (h0 : -2 ≤ h) (h2 : h ≤ 2) :
    0 ≤ 4 - h * h := by
  have hsq : h * h ≤ 4 := by
    cases Int.le_total 0 h with
    | inl hp =>
      exact Int.mul_le_mul h2 h2 hp (by decide : (0 : Int) ≤ 2)
    | inr hn =>
      have hnp : 0 ≤ -h := Int.neg_nonneg.mpr hn
      have hn2 : -h ≤ 2 := by
        have hx := Int.neg_le_neg h0
        exact hx
      have hm := Int.mul_le_mul hn2 hn2 hnp (by decide : (0 : Int) ≤ 2)
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  exact Int.sub_nonneg.mpr hsq

theorem thm13_verlet_shadow_antitone_hSq (pSq twoU h1 h2 gradSq : Int)
    (hg : 0 ≤ gradSq) (hh : h1 ≤ h2) :
    verletShadowScaled pSq twoU h2 gradSq ≤ verletShadowScaled pSq twoU h1 gradSq := by
  dsimp [verletShadowScaled]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hh hg) (4 * pSq + 4 * twoU)

theorem thm14_verlet_shadow_antitone_gradSq (pSq twoU hSq g1 g2 : Int)
    (hh : 0 ≤ hSq) (hg : g1 ≤ g2) :
    verletShadowScaled pSq twoU hSq g2 ≤ verletShadowScaled pSq twoU hSq g1 := by
  dsimp [verletShadowScaled]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hg hh) (4 * pSq + 4 * twoU)

theorem thm15_cauchy_schwarz_kinetic_gap (pSq gradSq twoU : Int)
    (hp : 0 ≤ pSq) (hb : gradSq ≤ twoU) :
    pSq * gradSq ≤ pSq * twoU :=
  Int.mul_le_mul_of_nonneg_left hb hp

theorem thm16_shadow_strict_below_edge (pSq twoU hSq gradSq : Int)
    (hh : 0 < hSq) (hg : 0 < gradSq) :
    verletShadowScaled pSq twoU hSq gradSq < hamTotalScaled pSq twoU := by
  dsimp [verletShadowScaled, hamTotalScaled]
  have hp := Int.mul_pos hh hg
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  have ha := Int.add_lt_add_left hn (4 * pSq + 4 * twoU)
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem thm17_symp_shadow_zero_at_origin (h : Int) :
    sympShadowScaled 0 0 h = 0 := by
  dsimp [sympShadowScaled]
  rw [Int.mul_zero, Int.add_zero]

theorem thm18_verlet_shadow_split (pSq twoU hSq gradSq : Int) :
    verletShadowScaled pSq twoU hSq gradSq = hamTotalScaled pSq twoU - hSq * gradSq := by
  rfl

theorem thm19_ham_scale_homog (k pSq twoU : Int) :
    hamTotalScaled (k * pSq) (k * twoU) = k * hamTotalScaled pSq twoU := by
  dsimp [hamTotalScaled]
  rw [Int.mul_left_comm 4 k pSq, Int.mul_left_comm 4 k twoU, ← Int.mul_add]

theorem thm20_two_u_quadratic_tightness (q : Int) :
    q * q ≤ q * q := Int.le_refl (q * q)

end HeavyBallVerletModifiedEnergy
