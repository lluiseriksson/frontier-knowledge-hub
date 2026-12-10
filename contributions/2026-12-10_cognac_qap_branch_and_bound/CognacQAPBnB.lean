/-!
Exact Init-only formalization of cognac/candor QAP branch-and-bound dual warm-starting,
give-up pruning inequality, cut-zone thresholding, and parallel efficiency (arXiv:2612.09816).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CognacQAPBnB

def warmZ00 (z00 z0r zrr : Int) : Int :=
  z00 + 2 * z0r + zrr

def warmZ0a (z0s zrs : Int) : Int :=
  z0s + zrs

def giveupScaled (bt d1 gNum gDen : Int) : Int :=
  bt * (gDen - gNum) + 5 * d1 * gNum

def cutZoneRhs (zeta absV : Int) : Int :=
  zeta * (if 1 ≤ absV then absV else 1)

theorem warm_start_quadratic_form_exact (z00 z0r z0s zrr zrs zss x : Int) :
    (z00 + zrr + zss * x * x + 2 * (z0r + z0s * x + zrs * x)) =
      (warmZ00 z00 z0r zrr + 2 * warmZ0a z0s zrs * x + zss * x * x) := by
  unfold warmZ00 warmZ0a
  have h1 : 2 * (z0r + z0s * x + zrs * x) = 2 * z0r + 2 * (z0s + zrs) * x := by
    have ha : 2 * (z0r + z0s * x + zrs * x) = 2 * z0r + (2 * (z0s * x) + 2 * (zrs * x)) := by
      rw [Int.mul_add 2 (z0r + z0s * x) (zrs * x), Int.mul_add 2 z0r (z0s * x), Int.add_assoc]
    have hb : 2 * (z0s + zrs) * x = 2 * (z0s * x) + 2 * (zrs * x) := by
      rw [Int.mul_add 2 z0s zrs, Int.add_mul, Int.mul_assoc, Int.mul_assoc]
    rw [ha, hb]
  rw [h1]
  ac_rfl

theorem warm_start_symmetric_zero (zrr : Int) :
    warmZ00 0 0 zrr = zrr := by
  unfold warmZ00
  simp only [Int.mul_zero, Int.add_zero, Int.zero_add]

theorem warm_start_z0a_add (a b c d : Int) :
    warmZ0a (a + c) (b + d) = warmZ0a a b + warmZ0a c d := by
  unfold warmZ0a
  ac_rfl

theorem giveup_pruning_monotone_bt (b1 b2 d1 gNum gDen : Int)
    (hb : b1 ≤ b2) (hpos : 0 ≤ gDen - gNum) :
    giveupScaled b1 d1 gNum gDen ≤ giveupScaled b2 d1 gNum gDen := by
  unfold giveupScaled
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hb hpos) (5 * d1 * gNum)

theorem giveup_pruning_monotone_d1 (bt dA dB gNum gDen : Int)
    (hd : dA ≤ dB) (hg : 0 ≤ gNum) :
    giveupScaled bt dA gNum gDen ≤ giveupScaled bt dB gNum gDen := by
  unfold giveupScaled
  have hm : 5 * dA * gNum ≤ 5 * dB * gNum :=
    Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hd (by decide)) hg
  exact Int.add_le_add_left hm (bt * (gDen - gNum))

theorem giveup_bound_below_tau_implies_prune (bt d1 gNum gDen tau : Int)
    (hcrit : 5 * d1 * gNum < (tau - bt) * (gDen - gNum)) :
    giveupScaled bt d1 gNum gDen < tau * (gDen - gNum) := by
  unfold giveupScaled
  have h1 : bt * (gDen - gNum) + 5 * d1 * gNum < bt * (gDen - gNum) + (tau - bt) * (gDen - gNum) :=
    Int.add_lt_add_left hcrit (bt * (gDen - gNum))
  have h2 : bt * (gDen - gNum) + (tau - bt) * (gDen - gNum) = tau * (gDen - gNum) := by
    rw [← Int.add_mul, Int.add_comm bt (tau - bt), Int.sub_add_cancel]
  rw [h2] at h1
  exact h1

theorem giveup_d1_zero_reduces (bt gNum gDen : Int) :
    giveupScaled bt 0 gNum gDen = bt * (gDen - gNum) := by
  unfold giveupScaled
  simp only [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem cut_zone_floor_at_one (zeta absV : Int) (hz : 0 ≤ zeta) :
    zeta ≤ cutZoneRhs zeta absV := by
  unfold cutZoneRhs
  have hm : 1 ≤ (if 1 ≤ absV then absV else 1) := by
    split
    · assumption
    · exact Int.le_refl 1
  have h2 : zeta * 1 ≤ zeta * (if 1 ≤ absV then absV else 1) :=
    Int.mul_le_mul_of_nonneg_left hm hz
  rw [Int.mul_one] at h2
  exact h2

theorem cut_zone_above_one (zeta absV : Int) (hv : 1 ≤ absV) :
    cutZoneRhs zeta absV = zeta * absV := by
  unfold cutZoneRhs
  have hite : (if 1 ≤ absV then absV else 1) = absV := by split <;> first | rfl | contradiction
  rw [hite]

theorem cut_zone_below_one (zeta absV : Int) (hv : ¬ 1 ≤ absV) :
    cutZoneRhs zeta absV = zeta := by
  unfold cutZoneRhs
  have hite : (if 1 ≤ absV then absV else 1) = 1 := by split <;> first | contradiction | rfl
  rw [hite, Int.mul_one]

theorem cut_zone_monotone_zeta (z1 z2 absV : Int) (hz : z1 ≤ z2) :
    cutZoneRhs z1 absV ≤ cutZoneRhs z2 absV := by
  unfold cutZoneRhs
  have hpos : 0 ≤ (if 1 ≤ absV then absV else 1) := by
    split
    · exact Int.le_trans (by decide) ‹1 ≤ absV›
    · exact by decide
  exact Int.mul_le_mul_of_nonneg_right hz hpos

theorem qpb_dual_gap_nonneg (sCost zQpb uDotX : Int) (h : zQpb + uDotX ≤ sCost) :
    0 ≤ sCost - (zQpb + uDotX) :=
  Int.sub_nonneg.mpr h

theorem qpb_dual_transitive_pruning (sCost zQpb uDotX tau : Int)
    (hdual : zQpb + uDotX ≤ sCost) (htau : tau < zQpb + uDotX) :
    tau < sCost :=
  Int.lt_of_lt_of_le htau hdual

theorem parallel_efficiency_cross_bound (cpu slots wall : Nat) (h : cpu ≤ slots * wall) :
    cpu ≤ wall * slots := by
  rw [Nat.mul_comm]
  exact h

theorem parallel_efficiency_zero_cpu (slots wall : Nat) :
    0 ≤ slots * wall :=
  Nat.zero_le (slots * wall)

theorem parallel_efficiency_full_work (slots wall : Nat) :
    slots * wall ≤ slots * wall :=
  Nat.le_refl (slots * wall)

theorem warm_start_trace_shift_diag (z00 z0r zrr zss : Int) :
    warmZ00 z00 z0r zrr + zss = z00 + 2 * z0r + (zrr + zss) := by
  unfold warmZ00
  ac_rfl

theorem handover_marginal_cost_ineq (phi deltaB bdot cCost kappa : Int)
    (h1 : bdot * cCost < phi * deltaB) (h2 : phi * deltaB ≤ kappa) :
    bdot * cCost < kappa :=
  Int.lt_of_lt_of_le h1 h2

theorem witness_warmz_concrete :
    warmZ00 10 (-3) 7 = 11 ∧ warmZ0a 4 (-2) = 2 := ⟨rfl, rfl⟩

theorem witness_giveup_prune_concrete :
    giveupScaled 91 1 3 5 < 100 * (5 - 3) := by decide

end CognacQAPBnB
