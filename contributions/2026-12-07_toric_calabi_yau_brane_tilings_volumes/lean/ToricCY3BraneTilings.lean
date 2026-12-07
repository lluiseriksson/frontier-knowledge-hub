namespace ToricCY3BraneTilings

def pickTwiceArea (iPts bPts : Nat) : Nat := 2 * iPts + bPts - 2

def torusChiralFields (g w : Nat) : Nat := g + w

def spiderShiftChi (chi : Nat) : Nat := chi + 4

def spiderShiftW (w : Nat) : Nat := w + 4

def f0PhaseIG : Nat := 4

def f0PhaseIChi : Nat := 8

def f0PhaseIW : Nat := 4

def f0PhaseIIG : Nat := 4

def f0PhaseIIChi : Nat := 12

def f0PhaseIIW : Nat := 8

theorem f0_pick_twice_area : pickTwiceArea 1 4 = 4 := rfl

theorem phase_I_euler : f0PhaseIG + f0PhaseIW = f0PhaseIChi := rfl

theorem phase_II_euler : f0PhaseIIG + f0PhaseIIW = f0PhaseIIChi := rfl

theorem phase_I_quartic_valence : 4 * f0PhaseIW = 2 * f0PhaseIChi := rfl

theorem phase_II_cubic_valence : 3 * f0PhaseIIW = 2 * f0PhaseIIChi := rfl

theorem spider_move_links_phases_chi :
    spiderShiftChi f0PhaseIChi = f0PhaseIIChi := rfl

theorem spider_move_links_phases_w :
    spiderShiftW f0PhaseIW = f0PhaseIIW := rfl

theorem spider_move_preserves_euler (g w chi : Nat) (h : g + w = chi) :
    g + spiderShiftW w = spiderShiftChi chi := by
  unfold spiderShiftW spiderShiftChi
  rw [← Nat.add_assoc g w 4, h]

theorem torus_euler_add_balance (g w : Nat) :
    g + w = torusChiralFields g w := rfl

theorem bip_vertex_parity_white_black (wBip : Nat) :
    2 * wBip / 2 = wBip := by
  rw [Nat.mul_comm 2 wBip]
  exact Nat.mul_div_cancel wBip (Nat.succ_pos 1)

theorem yp0_euler (p : Nat) :
    2 * p + 2 * p = 4 * p := by
  rw [← Nat.add_mul 2 2 p]

theorem yp0_quartic_valence (p : Nat) :
    4 * (2 * p) = 2 * (4 * p) := by
  rw [← Nat.mul_assoc 4 2 p, ← Nat.mul_assoc 2 4 p]

theorem pick_monotone_interior (i1 i2 b : Nat) (h : i1 <= i2) (hb : 2 <= b) :
    pickTwiceArea i1 b <= pickTwiceArea i2 b := by
  unfold pickTwiceArea
  have _ := hb
  exact Nat.sub_le_sub_right (Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) b) 2

theorem pick_monotone_boundary (i b1 b2 : Nat) (h : b1 <= b2) :
    pickTwiceArea i b1 <= pickTwiceArea i b2 := by
  unfold pickTwiceArea
  exact Nat.sub_le_sub_right (Nat.add_le_add_left h (2 * i)) 2

theorem phase_I_gauge_divides_double_chi : 2 * f0PhaseIChi = 4 * f0PhaseIG := rfl

theorem phase_II_gauge_divides_double_chi : 2 * f0PhaseIIChi = 6 * f0PhaseIIG := rfl

theorem unimodular_det_identity : 1 * 1 - 0 * 2 = 1 := rfl

theorem f0_sheared_area_invariance : 2 * 1 + 4 - 2 = 4 := rfl

theorem spider_gauge_count_invariant : f0PhaseIG = f0PhaseIIG := rfl

theorem bipartite_two_chi_even (chi : Nat) : 2 * chi % 2 = 0 := by
  rw [Nat.mul_comm 2 chi]
  exact Nat.mul_mod_left chi 2

end ToricCY3BraneTilings
