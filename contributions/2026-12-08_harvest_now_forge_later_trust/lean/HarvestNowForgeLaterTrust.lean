namespace HarvestNowForgeLaterTrust

/- Constructive Init-only formalization for arXiv:2612.11354 (Harvest-Now, Forge-Later trust windows). -/

def xEff (u : Bool) (x y : Nat) : Nat := if u then Nat.min x y else x
def rawWin (eff z : Nat) : Nat := eff - z
def fullWin (tauClear : Bool) (eff z : Nat) : Nat := if tauClear then rawWin eff z else 0

theorem x_eff_non_updatable (x y : Nat) : xEff false x y = x := rfl

theorem x_eff_updatable (x y : Nat) : xEff true x y = Nat.min x y := rfl

theorem x_eff_updatable_le_x (x y : Nat) : xEff true x y ≤ x := Nat.min_le_left x y

theorem x_eff_updatable_le_y (x y : Nat) : xEff true x y ≤ y := Nat.min_le_right x y

theorem updatable_le_non_updatable (x y : Nat) :
    xEff true x y ≤ xEff false x y := Nat.min_le_left x y

theorem raw_win_pos_iff (eff z : Nat) (h : z < eff) : 0 < rawWin eff z :=
  Nat.sub_pos_of_lt h

theorem raw_win_zero_of_le (eff z : Nat) (h : eff ≤ z) : rawWin eff z = 0 :=
  Nat.sub_eq_zero_of_le h

theorem raw_win_antitone_z (eff z1 z2 : Nat) (h : z1 ≤ z2) :
    rawWin eff z2 ≤ rawWin eff z1 :=
  Nat.sub_le_sub_left h eff

theorem raw_win_monotone_eff (e1 e2 z : Nat) (h : e1 ≤ e2) :
    rawWin e1 z ≤ rawWin e2 z :=
  Nat.sub_le_sub_right h z

theorem tau_ge_one_clears_window (eff z : Nat) : fullWin false eff z = 0 := rfl

theorem tau_lt_one_gives_raw (eff z : Nat) : fullWin true eff z = rawWin eff z := rfl

theorem prop_u0_pos_of_gt (x y z : Nat) (h : z < x) :
    0 < fullWin true (xEff false x y) z :=
  Nat.sub_pos_of_lt h

theorem prop_u1_pos_of_gt_both (x y z : Nat) (hx : z < x) (hy : z < y) :
    0 < fullWin true (xEff true x y) z := by
  show 0 < Nat.min x y - z
  have hm : z < Nat.min x y := Nat.lt_min.mpr ⟨hx, hy⟩
  exact Nat.sub_pos_of_lt hm

theorem prop_u1_zero_if_y_le_z (x y z : Nat) (hy : y ≤ z) :
    fullWin true (xEff true x y) z = 0 := by
  show Nat.min x y - z = 0
  exact Nat.sub_eq_zero_of_le (Nat.le_trans (Nat.min_le_right x y) hy)

theorem prop_u1_zero_if_x_le_z (x y z : Nat) (hx : x ≤ z) :
    fullWin true (xEff true x y) z = 0 := by
  show Nat.min x y - z = 0
  exact Nat.sub_eq_zero_of_le (Nat.le_trans (Nat.min_le_left x y) hx)

theorem bracket_monotone_y (x ymin ymax z : Nat) (h : ymin ≤ ymax) :
    fullWin true (xEff true x ymin) z ≤ fullWin true (xEff true x ymax) z := by
  show Nat.min x ymin - z ≤ Nat.min x ymax - z
  have hm : Nat.min x ymin ≤ Nat.min x ymax :=
    Nat.le_min.mpr ⟨Nat.min_le_left x ymin, Nat.le_trans (Nat.min_le_right x ymin) h⟩
  exact Nat.sub_le_sub_right hm z

theorem updatable_win_le_non_updatable (tauClear : Bool) (x y z : Nat) :
    fullWin tauClear (xEff true x y) z ≤ fullWin tauClear (xEff false x y) z := by
  cases tauClear with
  | false => exact Nat.le_refl 0
  | true => exact raw_win_monotone_eff (xEff true x y) (xEff false x y) z (updatable_le_non_updatable x y)

theorem exposed_implies_uncertain_or_exposed_hi (x ymin ymax z : Nat) (hy : ymin ≤ ymax)
    (h : 0 < fullWin true (xEff true x ymin) z) :
    0 < fullWin true (xEff true x ymax) z :=
  Nat.lt_of_lt_of_le h (bracket_monotone_y x ymin ymax z hy)

theorem full_win_monotone_tau_clear (eff z : Nat) :
    fullWin false eff z ≤ fullWin true eff z :=
  Nat.zero_le _

theorem horizon_gap_add (eff z : Nat) (h : z ≤ eff) :
    rawWin eff z + z = eff :=
  Nat.sub_add_cancel h

end HarvestNowForgeLaterTrust
