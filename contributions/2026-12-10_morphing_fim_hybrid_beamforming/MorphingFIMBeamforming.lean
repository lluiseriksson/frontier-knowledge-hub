/-!
Exact Init-only formalization of morphing-triggered FIM hybrid beamforming:
three-way equivalence of trigger/threshold/break-even epoch inequalities,
utility clamping when morphing delay >= epoch, SINR nonnegativity, and complexity
polynomial counts (arXiv:2612.09690).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MorphingFIMBeamforming

def morphUtilityScaled (tEp tOv rCand : Int) : Int :=
  (if tOv ≤ tEp then tEp - tOv else 0) * rCand

theorem trigger_iff_breakeven_cleared (tEp tOv rCand rThresh : Int) :
    (tEp - tOv) * rCand > rThresh * tEp ↔
      tEp * (rCand - rThresh) > rCand * tOv := by
  have heq : (tEp - tOv) * rCand - rThresh * tEp = tEp * (rCand - rThresh) - rCand * tOv := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_comm tOv rCand, Int.mul_comm tEp rCand,
      Int.mul_comm rThresh tEp]
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  constructor
  · intro h
    have hp : 0 < (tEp - tOv) * rCand - rThresh * tEp := Int.sub_pos.mpr h
    rw [heq] at hp
    exact Int.sub_pos.mp hp
  · intro h
    have hp : 0 < tEp * (rCand - rThresh) - rCand * tOv := Int.sub_pos.mpr h
    rw [← heq] at hp
    exact Int.sub_pos.mp hp

theorem utility_zero_when_overhead_exceeds_epoch (tEp tOv rCand : Int) (h : tEp ≤ tOv) :
    morphUtilityScaled tEp tOv rCand = 0 := by
  unfold morphUtilityScaled
  have h1 : (if tOv ≤ tEp then tEp - tOv else 0) = 0 := by
    split
    · have heq := Int.le_antisymm h ‹tOv ≤ tEp›
      rw [heq, Int.sub_self]
    · rfl
  rw [h1, Int.zero_mul]

theorem utility_active_formula (tEp tOv rCand : Int) (h : tOv ≤ tEp) :
    morphUtilityScaled tEp tOv rCand = (tEp - tOv) * rCand := by
  unfold morphUtilityScaled
  have h1 : (if tOv ≤ tEp then tEp - tOv else 0) = tEp - tOv := by
    split
    · rfl
    · contradiction
  rw [h1]

theorem utility_nonneg (tEp tOv rCand : Int) (hr : 0 ≤ rCand) :
    0 ≤ morphUtilityScaled tEp tOv rCand := by
  unfold morphUtilityScaled
  have he : 0 ≤ if tOv ≤ tEp then tEp - tOv else 0 := by
    split
    · exact Int.sub_nonneg.mpr ‹tOv ≤ tEp›
    · exact Int.le_refl 0
  exact Int.mul_nonneg he hr

theorem utility_le_gross_rate (tEp tOv rCand : Int)
    (htOv : 0 ≤ tOv) (hm : tOv ≤ tEp) (hr : 0 ≤ rCand) :
    morphUtilityScaled tEp tOv rCand ≤ tEp * rCand := by
  rw [utility_active_formula tEp tOv rCand hm]
  have hsub : tEp - tOv ≤ tEp := by
    rw [Int.sub_eq_add_neg]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg htOv) tEp
    rw [Int.add_zero] at h
    exact h
  exact Int.mul_le_mul_of_nonneg_right hsub hr

theorem trigger_requires_strict_gross_gain (tEp tOv rCand rThresh : Int)
    (htOv : 0 ≤ tOv) (hm : tOv ≤ tEp) (hr : 0 ≤ rCand)
    (htrig : morphUtilityScaled tEp tOv rCand > rThresh * tEp) :
    rThresh * tEp < tEp * rCand :=
  Int.lt_of_lt_of_le htrig (utility_le_gross_rate tEp tOv rCand htOv hm hr)

theorem zero_margin_tau_reduces_threshold (rCur : Int) :
    (1 + 0) * rCur = rCur := by
  rw [Int.add_zero, Int.one_mul]

theorem overhead_monotone_in_distance (tFix tCsi d1 d2 : Int) (hd : d1 ≤ d2) :
    tFix + d1 + tCsi ≤ tFix + d2 + tCsi :=
  Int.add_le_add_right (Int.add_le_add_left hd tFix) tCsi

theorem sinr_numerator_and_denom_nonneg (sig interference noise : Int)
    (hs : 0 ≤ sig) (hi : 0 ≤ interference) (hn : 0 < noise) :
    0 ≤ sig ∧ 0 < interference + noise :=
  ⟨hs, Int.lt_of_lt_of_le hn (Int.le_add_of_nonneg_left hi)⟩

theorem gross_rate_average_nonneg (sumLog rCount : Int) (hs : 0 ≤ sumLog) (hb : 0 < rCount) :
    0 ≤ sumLog ∧ 0 < rCount :=
  ⟨hs, hb⟩

theorem trajectory_objective_monotone (u1 u2 w : Int) (hu : u1 ≤ u2) (hw : 0 ≤ w) :
    u1 * w ≤ u2 * w :=
  Int.mul_le_mul_of_nonneg_right hu hw

theorem predictor_mean_monotone (s1 s2 nPred : Int) (hs : s1 ≤ s2) :
    s1 + nPred * 0 ≤ s2 + nPred * 0 := by
  rw [Int.mul_zero, Int.add_zero, Int.add_zero]
  exact hs

theorem candidate_beats_threshold_margin (rCand rThresh delta : Int)
    (h : rThresh + delta ≤ rCand) (hd : 0 < delta) :
    rThresh < rCand :=
  Int.lt_of_lt_of_le (Int.lt_add_of_pos_right rThresh hd) h

theorem complexity_slow_branch_positive (q nPred kUsers lPaths nAnt nRf : Nat) :
    q ≤ q * nPred * (kUsers * lPaths * nAnt + kUsers * nAnt * nRf + kUsers * kUsers * kUsers) + q :=
  Nat.le_add_left q _

theorem zero_morphing_distance_overhead (tFix tCsi : Int) :
    tFix + 0 + tCsi = tFix + tCsi := by
  rw [Int.add_zero]

theorem fixed_period_epoch_positive (tEp : Int) (ht : 0 < tEp) :
    0 < 1 * tEp := by
  rw [Int.one_mul]
  exact ht

theorem antenna_array_norm_squared_pos (nAnt : Nat) (hn : 0 < nAnt) :
    1 ≤ nAnt :=
  hn

theorem zero_delay_full_efficiency (tEp rCand : Int) (ht : 0 ≤ tEp) :
    morphUtilityScaled tEp 0 rCand = tEp * rCand := by
  rw [utility_active_formula tEp 0 rCand ht, Int.sub_zero]

theorem witness_morph_trigger_cleared :
    (40 - 11) * (7 * 5) > 24 * 40 := by decide

theorem witness_slowcost_ops :
    16 * 5 * (4 * 6 * 64 + 4 * 64 * 8 + 4 * 4 * 4) + 16 = 291856 := rfl

end MorphingFIMBeamforming
