namespace HadwigerMinorFree200tColoring

def hadwigerOrdinaryBound (t : Nat) : Nat :=
  200 * t

def hadwigerListBound (t : Nat) : Nat :=
  219 * t

def fractionalHadwigerBound (t : Nat) : Nat :=
  2 * t

def twEdgeThreshold (ell v : Nat) : Nat :=
  5 * ell * v

def kkyDegreeThreshold (n ell : Nat) : Nat :=
  (n - 2) / 2 + ell

theorem ordinary_le_list_bound (t : Nat) :
    hadwigerOrdinaryBound t <= hadwigerListBound t := by
  unfold hadwigerOrdinaryBound hadwigerListBound
  exact Nat.mul_le_mul_right t (by decide : 200 <= 219)

theorem fractional_le_ordinary_bound (t : Nat) :
    fractionalHadwigerBound t <= hadwigerOrdinaryBound t := by
  unfold fractionalHadwigerBound hadwigerOrdinaryBound
  exact Nat.mul_le_mul_right t (by decide : 2 <= 200)

theorem hadwiger_bound_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    hadwigerOrdinaryBound t1 <= hadwigerOrdinaryBound t2 := by
  unfold hadwigerOrdinaryBound
  exact Nat.mul_le_mul_left 200 h

theorem list_bound_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    hadwigerListBound t1 <= hadwigerListBound t2 := by
  unfold hadwigerListBound
  exact Nat.mul_le_mul_left 219 h

theorem tree_hadwiger_one :
    fractionalHadwigerBound 1 = 2 := by decide

theorem vertex_deletion_step (chi z : Nat) :
    chi - z <= chi := Nat.sub_le chi z

theorem vertex_deletion_add_back (chi z : Nat) (h : z <= chi) :
    (chi - z) + z = chi := Nat.sub_add_cancel h

theorem degeneracy_bound_pos (q : Nat) :
    1 <= q + 1 := Nat.le_add_left 1 q

theorem degeneracy_monotone (q1 q2 : Nat) (h : q1 <= q2) :
    q1 + 1 <= q2 + 1 := Nat.add_le_add_right h 1

theorem nguyen_threshold_49_16 (chi k : Nat) (h : 49 * k <= 16 * chi) :
    3 * k <= chi := by
  have h48 : 48 * k <= 49 * k := Nat.mul_le_mul_right k (by decide : 48 <= 49)
  have h16 : 16 * (3 * k) <= 16 * chi := by
    rw [← Nat.mul_assoc 16 3 k]
    exact Nat.le_trans h48 h
  exact Nat.le_of_mul_le_mul_left h16 (by decide : 0 < 16)

theorem nguyen_remaining_chi (chi k : Nat) (h : 49 * k <= 16 * chi) :
    k + 2 <= chi - (2 * k) + 2 := by
  have h3k : 3 * k <= chi := nguyen_threshold_49_16 chi k h
  have hk : k <= chi - 2 * k := by
    have hsum : 3 * k = k + 2 * k := by
      have ha : (1 + 2) * k = 1 * k + 2 * k := Nat.add_mul 1 2 k
      rw [Nat.one_mul] at ha
      exact ha
    rw [hsum] at h3k
    exact Nat.le_sub_of_add_le h3k
  exact Nat.add_le_add_right hk 2

theorem tw_density_min_vertices (ell : Nat) :
    2 * (5 * ell * (10 * ell + 1)) = (10 * ell) * (10 * ell + 1) := by
  rw [← Nat.mul_assoc 2 (5 * ell) (10 * ell + 1), ← Nat.mul_assoc 2 5 ell]

theorem tw_density_simple_graph_fit (ell v : Nat) (hv : 10 * ell + 1 <= v) :
    10 * ell <= v - 1 :=
  Nat.le_sub_of_add_le hv

theorem kky_min_verts_positive (ell : Nat) (hell : 2 <= ell) :
    7 <= 4 * ell - 1 := by
  have h8 : 8 <= 4 * ell := Nat.mul_le_mul_left 4 hell
  exact Nat.le_sub_of_add_le h8

theorem lry_min_verts_positive (m : Nat) (hm : 5 <= m) :
    13 <= 2 * m + 3 := by
  have h10 : 10 <= 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.add_le_add_right h10 3

theorem k_subdiv_hadwiger_k5 : hadwigerOrdinaryBound 4 = 800 := by decide

theorem list_gap_above_ordinary (t : Nat) :
    hadwigerListBound t - hadwigerOrdinaryBound t = 19 * t := by
  unfold hadwigerListBound hadwigerOrdinaryBound
  have h219 : 219 * t = 19 * t + 200 * t := Nat.add_mul 19 200 t
  rw [h219, Nat.add_sub_cancel]

theorem clique_minor_complete_verts (t : Nat) :
    t <= t + 1 := Nat.le_succ t

theorem two_connected_link_verts (ell : Nat) (h : 1 <= ell) :
    2 <= 2 * ell := Nat.mul_le_mul_left 2 h

theorem c5_chromatic_below_bound : 3 <= hadwigerOrdinaryBound 2 := by decide

end HadwigerMinorFree200tColoring
