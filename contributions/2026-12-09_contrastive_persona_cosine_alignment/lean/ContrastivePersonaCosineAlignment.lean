namespace ContrastivePersonaCosineAlignment

def pairCancelDiff (c a v0 etaP etaM : Int) : Int :=
  (c + a * v0 + etaP) - (c + etaM)
def alignmentSqNum (u : Int) : Int := u * u
def alignmentDen (u q : Int) : Int := u * u + q
def cosineDefectNum (u q : Int) : Int := alignmentDen u q - alignmentSqNum u
def pythNormSq (u q : Int) : Int := u * u + q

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

theorem thm01_shared_component_cancellation (c a v0 etaP etaM : Int) :
    pairCancelDiff c a v0 etaP etaM = a * v0 + (etaP - etaM) := by
  dsimp [pairCancelDiff]
  have s1 : c + a * v0 + etaP - (c + etaM) = (c + a * v0 + etaP) + -(c + etaM) := Int.sub_eq_add_neg
  have s2 : etaP - etaM = etaP + -etaM := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.add_assoc c (a * v0) etaP,
      swap4 c (a * v0 + etaP) (-c) (-etaM), Int.add_right_neg, Int.zero_add,
      Int.add_assoc (a * v0) etaP (-etaM)]

theorem thm02_zero_nuisance_exact_signal (c a v0 : Int) :
    pairCancelDiff c a v0 0 0 = a * v0 := by
  rw [thm01_shared_component_cancellation c a v0 0 0, Int.sub_self, Int.add_zero]

theorem thm03_cosine_defect_eq_perp (u q : Int) :
    cosineDefectNum u q = q := by
  dsimp [cosineDefectNum, alignmentDen, alignmentSqNum]
  have s1 : u * u + q - u * u = u * u + q + -(u * u) := Int.sub_eq_add_neg
  rw [s1, Int.add_comm (u * u) q, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm04_alignment_sq_le_den (u q : Int) (hq : 0 ≤ q) :
    alignmentSqNum u ≤ alignmentDen u q := by
  dsimp [alignmentSqNum, alignmentDen]
  have ha := Int.add_le_add_left hq (u * u)
  rw [Int.add_zero] at ha
  exact ha

theorem thm05_alignment_sq_nonneg (u : Int) :
    0 ≤ alignmentSqNum u := sq_nonneg u

theorem thm06_alignment_den_nonneg (u q : Int) (hq : 0 ≤ q) :
    0 ≤ alignmentDen u q :=
  Int.add_nonneg (sq_nonneg u) hq

theorem thm07_alignment_den_pos (u q : Int) (hu : u ≠ 0) (hq : 0 ≤ q) :
    0 < alignmentDen u q := by
  dsimp [alignmentDen]
  have hsq : 0 < u * u := by
    cases Int.lt_trichotomy u 0 with
    | inl hn =>
      have hp : 0 < -u := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hu hz)
      | inr hp => exact Int.mul_pos hp hp
  have ha := Int.add_le_add_left hq (u * u)
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le hsq ha

theorem thm08_perfect_alignment_when_zero_perp (u : Int) :
    alignmentSqNum u = alignmentDen u 0 := by
  dsimp [alignmentSqNum, alignmentDen]
  exact (Int.add_zero (u * u)).symm

theorem thm09_strict_sub_unity_when_perp_pos (u q : Int) (hq : 0 < q) :
    alignmentSqNum u < alignmentDen u q := by
  dsimp [alignmentSqNum, alignmentDen]
  have ha := Int.add_lt_add_left hq (u * u)
  rw [Int.add_zero] at ha
  exact ha

theorem thm10_cosine_monotone_in_u_gap (u1 u2 q : Int) (hq : 0 ≤ q) (hu : u1 * u1 ≤ u2 * u2) :
    u1 * u1 * (u2 * u2 + q) ≤ u2 * u2 * (u1 * u1 + q) := by
  rw [Int.mul_add (u1 * u1), Int.mul_add (u2 * u2),
      Int.mul_comm (u1 * u1) (u2 * u2)]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hu hq) (u2 * u2 * (u1 * u1))

theorem thm11_cosine_antitone_in_perp (u q1 q2 : Int) (hq : q1 ≤ q2) :
    alignmentDen u q1 ≤ alignmentDen u q2 := by
  dsimp [alignmentDen]
  exact Int.add_le_add_left hq (u * u)

theorem thm12_orthogonal_dot_cancellation (u vx vy muX muY : Int)
    (hunit : vx * vx + vy * vy = 1) (hu : u = muX * vx + muY * vy) :
    (muX - u * vx) * vx + (muY - u * vy) * vy = 0 := by
  rw [Int.sub_mul, Int.sub_mul]
  have s1 : muX * vx - u * vx * vx = muX * vx + -(u * vx * vx) := Int.sub_eq_add_neg
  have s2 : muY * vy - u * vy * vy = muY * vy + -(u * vy * vy) := Int.sub_eq_add_neg
  rw [s1, s2, swap4 (muX * vx) (-(u * vx * vx)) (muY * vy) (-(u * vy * vy)), ← hu,
      Int.mul_assoc u vx vx, Int.mul_assoc u vy vy, ← Int.neg_add,
      ← Int.mul_add u (vx * vx) (vy * vy), hunit, Int.mul_one, Int.add_right_neg]

theorem thm13_pyth_norm_even_u (u q : Int) :
    pythNormSq (-u) q = pythNormSq u q := by
  dsimp [pythNormSq]
  have hu : (-u) * (-u) = u * u := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hu]

theorem thm14_nuisance_antipair_flip (c a v0 etaP etaM : Int) :
    pairCancelDiff c (-a) v0 etaM etaP = -pairCancelDiff c a v0 etaP etaM := by
  rw [thm01_shared_component_cancellation, thm01_shared_component_cancellation,
      Int.neg_mul, Int.neg_add]
  have hflip : etaM - etaP = -(etaP - etaM) := by
    have s1 : etaM - etaP = etaM + -etaP := Int.sub_eq_add_neg
    have s2 : etaP - etaM = etaP + -etaM := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm etaM (-etaP)]
  rw [hflip]

theorem thm15_pyth_norm_ge_perp (u q : Int) :
    q ≤ pythNormSq u q := by
  dsimp [pythNormSq]
  have ha := Int.add_le_add_right (sq_nonneg u) q
  rw [Int.zero_add] at ha
  exact ha

theorem thm16_cosine_sq_add_defect (u q : Int) :
    alignmentSqNum u + cosineDefectNum u q = alignmentDen u q := by
  rw [thm03_cosine_defect_eq_perp u q]
  rfl

theorem thm17_noise_variance_shrink (vSq : Int) (hv : 0 ≤ vSq) (n1 n2 : Int) (hn : n1 ≤ n2) :
    n1 * vSq ≤ n2 * vSq := Int.mul_le_mul_of_nonneg_right hn hv

theorem thm18_zero_signal_pure_noise (q : Int) :
    alignmentSqNum 0 + q = q := by
  dsimp [alignmentSqNum]
  exact Int.zero_add q

theorem thm19_sign_flip_preserves_align_sq (u q : Int) :
    alignmentDen (-u) q = alignmentDen u q :=
  thm13_pyth_norm_even_u u q

theorem thm20_unit_vector_norm_identity : (3 : Int) * 3 + 4 * 4 = 5 * 5 := by decide

end ContrastivePersonaCosineAlignment
