namespace SevenLocatedFiveSystolicGroups

def planarDwheelBdry (k ell : Nat) : Nat :=
  k + ell - 4

def nonplanarDwheelBdry (k ell : Nat) : Nat :=
  k + ell - 3

def diskTwiceEdges (f b : Nat) : Nat :=
  3 * f + b

theorem planar_55_bdry : planarDwheelBdry 5 5 = 6 := by decide

theorem nonplanar_55_bdry : nonplanarDwheelBdry 5 5 = 7 := by decide

theorem planar_56_bdry : planarDwheelBdry 5 6 = 7 := by decide

theorem nonplanar_56_exceeds_7 : 8 <= nonplanarDwheelBdry 5 6 := by decide

theorem planar_66_exceeds_7 : 8 <= planarDwheelBdry 6 6 := by decide

theorem nonplanar_gt_planar (k ell : Nat) (hk : 4 <= k) (hl : 4 <= ell) :
    planarDwheelBdry k ell + 1 = nonplanarDwheelBdry k ell := by
  unfold planarDwheelBdry nonplanarDwheelBdry
  have h8 : 8 <= k + ell := Nat.add_le_add hk hl
  have h4 : 4 <= k + ell := Nat.le_trans (by decide : 4 <= 8) h8
  have h3 : 3 <= k + ell := Nat.le_trans (by decide : 3 <= 4) h4
  have hs : (k + ell - 4) + 4 = (k + ell - 3) + 3 := by
    rw [Nat.sub_add_cancel h4, Nat.sub_add_cancel h3]
  have h1 : (k + ell - 4 + 1) + 3 = (k + ell - 3) + 3 := by
    rw [Nat.add_assoc (k + ell - 4) 1 3]
    exact hs
  exact Nat.add_right_cancel h1

theorem planar_monotone_left (k1 k2 ell : Nat) (h : k1 <= k2) :
    planarDwheelBdry k1 ell <= planarDwheelBdry k2 ell := by
  unfold planarDwheelBdry
  exact Nat.sub_le_sub_right (Nat.add_le_add_right h ell) 4

theorem planar_monotone_right (k ell1 ell2 : Nat) (h : ell1 <= ell2) :
    planarDwheelBdry k ell1 <= planarDwheelBdry k ell2 := by
  unfold planarDwheelBdry
  exact Nat.sub_le_sub_right (Nat.add_le_add_left h k) 4

theorem nonplanar_monotone (k1 k2 ell1 ell2 : Nat) (hk : k1 <= k2) (hl : ell1 <= ell2) :
    nonplanarDwheelBdry k1 ell1 <= nonplanarDwheelBdry k2 ell2 := by
  unfold nonplanarDwheelBdry
  exact Nat.sub_le_sub_right (Nat.add_le_add hk hl) 3

theorem disk_euler_scaled_gauss_bonnet (v e f b : Nat) (heuler : v + f = e + 1) (htri : 3 * f + b = 2 * e) :
    6 * v = 6 + 2 * e + 2 * b := by
  have h6 : 6 * (v + f) = 6 * (e + 1) := congrArg (6 * ·) heuler
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_one] at h6
  have h2t : 2 * (3 * f + b) = 2 * (2 * e) := congrArg (2 * ·) htri
  rw [Nat.mul_add, ← Nat.mul_assoc 2 3 f, ← Nat.mul_assoc 2 2 e] at h2t
  have h2t' : 6 * f + 2 * b = 4 * e := h2t
  have hadd : 6 * v + (6 * f + 2 * b) = 6 * e + 6 + 2 * b := by
    rw [← Nat.add_assoc (6 * v) (6 * f) (2 * b), h6]
  rw [h2t'] at hadd
  have hsplit : 6 * e + 6 + 2 * b = (6 + 2 * e + 2 * b) + 4 * e := by
    have h642 : 6 * e = 2 * e + 4 * e := Nat.add_mul 2 4 e
    rw [h642, Nat.add_assoc (2 * e) (4 * e) 6, Nat.add_comm (4 * e) 6,
        ← Nat.add_assoc (2 * e) 6 (4 * e), Nat.add_comm (2 * e) 6,
        Nat.add_assoc (6 + 2 * e) (4 * e) (2 * b),
        Nat.add_comm (4 * e) (2 * b), ← Nat.add_assoc (6 + 2 * e) (2 * b) (4 * e)]
  rw [hsplit] at hadd
  exact Nat.add_right_cancel hadd

theorem wheel_5_curvature_positive : (6 : Int) - 5 = 1 := by decide

theorem wheel_6_curvature_zero : (6 : Int) - 6 = 0 := by decide

theorem wheel_7_curvature_neg : (6 : Int) - 7 = -1 := by decide

theorem disk_55_faces_count : 5 + 5 - 2 = 8 := by decide

theorem disk_56_faces_count : 5 + 6 - 2 = 9 := by decide

theorem disk_55_euler_check : 8 + 8 = 15 + 1 := by decide

theorem disk_56_euler_check : 9 + 9 = 17 + 1 := by decide

theorem locally_5_large_implies_4_large (x : Nat) (h : 5 <= x) :
    4 <= x :=
  Nat.le_trans (by decide : 4 <= 5) h

theorem seven_loc_implies_planar_if_56 (k ell : Nat) (hk : 5 <= k) (hl : 6 <= ell) :
    8 <= nonplanarDwheelBdry k ell := by
  have h := nonplanar_monotone 5 k 6 ell hk hl
  exact Nat.le_trans nonplanar_56_exceeds_7 h

theorem dwheel_min_internal_verts : 1 + 1 = 2 := rfl

end SevenLocatedFiveSystolicGroups
