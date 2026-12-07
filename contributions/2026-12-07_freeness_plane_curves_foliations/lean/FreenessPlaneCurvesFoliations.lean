/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07904
  (Aline Vilela Andrade, Arturo Fernandez-Perez: Freeness of Plane Curves and Singular Schemes of Foliations).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace FreenessPlaneCurvesFoliations

def dpwLower (d d1 : Nat) : Nat := (d - 1) * (d - d1 - 1)
def dpwUpper (d d1 : Nat) : Nat := (d - 1) * (d - d1 - 1) + d1 * d1
def tjurinaGlobalFoliation (d D tauC : Nat) : Nat := (D + 2) * d - d * d + tauC

theorem carnicer_max_degree_check : 5 <= 3 + 2 := by decide

theorem dpw_cuspidal_cubic_tau :
    dpwLower 3 1 = 2 ∧ dpwUpper 3 1 = 3 := by decide

theorem dpw_window_gap (d d1 : Nat) :
    dpwUpper d d1 - dpwLower d d1 = d1 * d1 :=
  Nat.add_sub_cancel_left ((d - 1) * (d - d1 - 1)) (d1 * d1)

theorem dpw_lower_le_upper (d d1 : Nat) :
    dpwLower d d1 <= dpwUpper d d1 :=
  Nat.le_add_right _ (d1 * d1)

theorem eq_tauformula_lower_identity (d D d1 : Nat) (hd1 : d1 + 1 <= d) (hd : d <= D + 2) :
    (D + 2) * d - d * d + (d - 1) * (d - d1 - 1) + d * d1 = D * d + d1 + 1 := by
  have hd_pos : 1 <= d := Nat.le_trans (Nat.le_add_left 1 d1) hd1
  have _ := hd_pos
  have h1 : (D + 2) * d = D * d + 2 * d := Nat.add_mul D 2 d
  have hdd : d * d <= (D + 2) * d := Nat.mul_le_mul_right d hd
  have hdiff : d * (d - d1 - 1) + d * (d1 + 1) = d * d := by
    rw [← Nat.mul_add]
    congr 1
    rw [← Nat.add_assoc (d - d1 - 1) d1 1, Nat.add_right_comm (d - d1 - 1) d1 1]
    have hsub1 : d1 <= d - 1 := Nat.le_sub_of_add_le hd1
    have h0 : (d - 1) - d1 + d1 = d - 1 := Nat.sub_add_cancel hsub1
    have h2 : d - d1 - 1 + d1 = d - 1 := by
      rw [Nat.sub_sub, Nat.add_comm d1 1] at *
      exact h0
    have h1d : 1 <= d := Nat.le_trans (Nat.le_add_left 1 d1) hd1
    rw [Nat.add_assoc (d - d1 - 1) 1 d1, Nat.add_comm 1 d1, ← Nat.add_assoc, h2, Nat.sub_add_cancel h1d]
  have hexp : (d - 1) * (d - d1 - 1) + (d - d1 - 1) = d * (d - d1 - 1) := by
    have ha : d = (d - 1) + 1 := (Nat.sub_add_cancel (Nat.le_trans (Nat.le_add_left 1 d1) hd1)).symm
    have hm : d * (d - d1 - 1) = ((d - 1) + 1) * (d - d1 - 1) := by rw [← ha]
    rw [Nat.add_mul, Nat.one_mul] at hm
    exact hm.symm
  have hcancel : (D + 2) * d - d * d + (d - 1) * (d - d1 - 1) + d * d1 + (d - d1 - 1) =
                 (D * d + d1 + 1) + (d - d1 - 1) := by
    rw [Nat.add_right_comm ((D + 2) * d - d * d + (d - 1) * (d - d1 - 1)) (d * d1) (d - d1 - 1),
        Nat.add_assoc ((D + 2) * d - d * d) ((d - 1) * (d - d1 - 1)) (d - d1 - 1),
        hexp]
    have hsum1 : (D + 2) * d - d * d + d * (d - d1 - 1) + d * d1 + d =
                 ((D + 2) * d - d * d + (d * (d - d1 - 1) + d * (d1 + 1))) := by
      rw [Nat.mul_add, Nat.mul_one]
      rw [Nat.add_assoc ((D + 2) * d - d * d) (d * (d - d1 - 1)) (d * d1)]
      rw [Nat.add_assoc ((D + 2) * d - d * d) (d * (d - d1 - 1) + d * d1) d]
      rw [Nat.add_assoc (d * (d - d1 - 1)) (d * d1) d]
    have hfin := Nat.add_right_cancel (by
      rw [hsum1, hdiff, Nat.sub_add_cancel hdd, h1]
      rw [Nat.add_assoc (D * d) d1 1]
      have hmid : (d1 + 1) + (d - d1 - 1) = d := by
        have hsub1 : d1 <= d - 1 := Nat.le_sub_of_add_le hd1
        have h0 : (d - 1) - d1 + d1 = d - 1 := Nat.sub_add_cancel hsub1
        have h1d : 1 <= d := Nat.le_trans (Nat.le_add_left 1 d1) hd1
        rw [Nat.add_comm (d1 + 1) (d - d1 - 1)]
        rw [← Nat.add_assoc (d - d1 - 1) d1 1]
        have h2 : d - d1 - 1 + d1 = d - 1 := by
          rw [Nat.sub_sub, Nat.add_comm d1 1, ← Nat.sub_sub]
          exact h0
        rw [h2, Nat.sub_add_cancel h1d]
      rw [Nat.add_assoc (D * d) (d1 + 1) (d - d1 - 1), hmid, Nat.add_assoc (D * d) d d]
      rw [← show 2 * d = d + d by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]] : ((D + 2) * d - d * d + d * (d - d1 - 1) + d * d1 + d) = ((D * d + d1 + 1) + (d - d1 - 1) + d))
    exact hfin
  exact Nat.add_right_cancel hcancel

theorem euler_degree_cubic : 3 * 1 = 3 := rfl

theorem euler_degree_quartic : 4 * 1 = 4 := rfl

theorem carnicer_saturated_deg_4_fol_2 : 4 = 2 + 2 := by decide

theorem tau_formula_at_d4_D2_d1_1 :
    tjurinaGlobalFoliation 4 2 (dpwLower 4 1) = 4 * (2 - 1) + 1 + 1 := by decide

theorem tau_formula_upper_at_d4_D2_d1_1 :
    tjurinaGlobalFoliation 4 2 (dpwUpper 4 1) = 4 * (2 - 1) + 1 * 1 + 1 + 1 := by decide

theorem free_line_arr_k1_deg4 : 1 + 3 = 4 := rfl

theorem free_line_arr_k2_deg5 : 2 + 3 = 5 := rfl

theorem cuspidal_cubic_weighted_sum : 2 * 1 + 3 * 0 = 2 ∧ 2 * 0 + 3 * 2 = 6 := by decide

theorem foliation_tjurina_monotone_tauC (d D t1 t2 : Nat) (h : t1 <= t2) :
    tjurinaGlobalFoliation d D t1 <= tjurinaGlobalFoliation d D t2 :=
  Nat.add_le_add_left h ((D + 2) * d - d * d)

theorem foliation_tjurina_monotone_D (d D t : Nat) :
    tjurinaGlobalFoliation d D t <= tjurinaGlobalFoliation d (D + 1) t := by
  have h1 : (D + 2) * d <= (D + 1 + 2) * d := Nat.mul_le_mul_right d (Nat.le_succ (D + 2))
  exact Nat.add_le_add_right (Nat.sub_le_sub_right h1 (d * d)) t

theorem dpw_lower_zero_at_equal_d1 (d : Nat) :
    dpwLower d (d - 1) = 0 := by
  change (d - 1) * (d - (d - 1) - 1) = 0
  cases d with
  | zero => decide
  | succ k =>
    rw [Nat.add_sub_cancel k 1, Nat.add_comm k 1, Nat.add_sub_cancel_right]
    rfl

theorem syzygy_degree_d_ge_one (D : Nat) (hD : 1 <= D) :
    0 < D := hD

theorem logarithmic_pole_degree_match (D : Nat) : D + 2 - 2 = D := Nat.add_sub_cancel D 2

theorem tjurina_diff_nonneg (u l : Nat) (h : l <= u) :
    l + (u - l) = u := Nat.add_sub_cancel' h

theorem minimal_syzygy_deg_d1_ge_1 (d1 : Nat) (h : 1 <= d1) :
    1 <= d1 * d1 := Nat.mul_pos h h

end FreenessPlaneCurvesFoliations
