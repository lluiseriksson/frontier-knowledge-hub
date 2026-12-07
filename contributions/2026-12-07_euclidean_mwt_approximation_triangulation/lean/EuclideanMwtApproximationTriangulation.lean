namespace EuclideanMwtApproximationTriangulation

def triEdgeCount (n h : Nat) : Nat :=
  3 * n - 3 - h

def triFaceCount (n h : Nat) : Nat :=
  2 * n - 2 - h

def twoChainCenterSpan (s t : Nat) : Nat :=
  t - s

theorem convex_gon_edges (k : Nat) (hk : 3 <= k) :
    triEdgeCount k k = 2 * k - 3 := by
  unfold triEdgeCount
  have h3k : 3 <= 3 * k := by
    have ha : 3 * 3 <= 3 * k := Nat.mul_le_mul_left 3 hk
    exact Nat.le_trans (by decide : 3 <= 3 * 3) ha
  have hsub1 : 3 * k - 3 - k = 3 * k - k - 3 := by
    rw [Nat.sub_right_comm (3 * k) 3 k]
  have h2k : 3 * k - k = 2 * k := by
    have ha : 3 * k = 2 * k + 1 * k := Nat.add_mul 2 1 k
    rw [Nat.one_mul] at ha
    rw [ha, Nat.add_sub_cancel]
  have _ := h3k
  rw [hsub1, h2k]

theorem convex_gon_faces (k : Nat) :
    triFaceCount k k = k - 2 := by
  unfold triFaceCount
  have hsub1 : 2 * k - 2 - k = 2 * k - k - 2 := Nat.sub_right_comm (2 * k) 2 k
  have hk : 2 * k - k = k := by
    have ha : 2 * k = 1 * k + 1 * k := Nat.add_mul 1 1 k
    rw [Nat.one_mul] at ha
    rw [ha, Nat.add_sub_cancel]
  rw [hsub1, hk]

theorem euler_deg_sum_identity (n h : Nat) (hn : h <= n) (hh : 3 <= h) :
    2 * triEdgeCount n h = 3 * triFaceCount n h + h := by
  unfold triEdgeCount triFaceCount
  have h3n : 3 + h <= 3 * n := by
    have ha : 3 + h <= 3 + n := Nat.add_le_add_left hn 3
    have hb : 3 + n <= 3 * n := by
      have hc : 3 <= n := Nat.le_trans hh hn
      have hd : 3 + n <= 2 * n + n := by
        apply Nat.add_le_add_right
        have he : 2 * 3 <= 2 * n := Nat.mul_le_mul_left 2 hc
        exact Nat.le_trans (by decide : 3 <= 2 * 3) he
      have hf : 2 * n + n = 3 * n := by
        have hg : 2 * n + 1 * n = (2 + 1) * n := (Nat.add_mul 2 1 n).symm
        rw [Nat.one_mul] at hg
        exact hg
      exact Nat.le_trans hd (Nat.le_of_eq hf)
    exact Nat.le_trans ha hb
  have h2n : 2 + h <= 2 * n := by
    have ha : 2 + h <= 2 + n := Nat.add_le_add_left hn 2
    have hc : 3 <= n := Nat.le_trans hh hn
    have hb : 2 + n <= 2 * n := by
      have hd : 2 <= n := Nat.le_trans (by decide : 2 <= 3) hc
      have he : 2 + n <= n + n := Nat.add_le_add_right hd n
      have hf : n + n = 2 * n := by
        have hg : 1 * n + 1 * n = (1 + 1) * n := (Nat.add_mul 1 1 n).symm
        rw [Nat.one_mul] at hg
        exact hg
      exact Nat.le_trans he (Nat.le_of_eq hf)
    exact Nat.le_trans ha hb
  have hlhs : 2 * (3 * n - 3 - h) + 2 * (3 + h) = 6 * n := by
    have ha : 3 * n - 3 - h = 3 * n - (3 + h) := Nat.sub_sub (3 * n) 3 h
    rw [ha, ← Nat.mul_add 2 (3 * n - (3 + h)) (3 + h), Nat.sub_add_cancel h3n, ← Nat.mul_assoc]
  have hrhs : 3 * (2 * n - 2 - h) + 3 * (2 + h) = 6 * n := by
    have ha : 2 * n - 2 - h = 2 * n - (2 + h) := Nat.sub_sub (2 * n) 2 h
    rw [ha, ← Nat.mul_add 3 (2 * n - (2 + h)) (2 + h), Nat.sub_add_cancel h2n, ← Nat.mul_assoc]
  have hdiff : 2 * (3 + h) = 3 * (2 + h) - h := by
    rw [Nat.mul_add, Nat.mul_add]
    -- 6 + 2*h = (6 + 3*h) - h
    have hadd : (6 + 3 * h) - h = 6 + 2 * h := by
      have hsub : 1 * h <= 3 * h := Nat.mul_le_mul_right h (by decide : 1 <= 3)
      rw [Nat.one_mul] at hsub
      rw [Nat.add_sub_assoc hsub 6]
      have h3 : 3 * h - h = 2 * h := by
        have hmul : 3 * h = 2 * h + 1 * h := Nat.add_mul 2 1 h
        rw [Nat.one_mul] at hmul
        rw [hmul, Nat.add_sub_cancel]
      rw [h3]
    exact hadd.symm
  -- Combine via adding (6 + 2*h) to both sides
  have heq : 2 * (3 * n - 3 - h) + (6 + 2 * h) = (3 * (2 * n - 2 - h) + h) + (6 + 2 * h) := by
    have hl : 2 * (3 * n - 3 - h) + (6 + 2 * h) = 6 * n := by
      rw [← Nat.mul_add 2 3 h]
      exact hlhs
    have hr : (3 * (2 * n - 2 - h) + h) + (6 + 2 * h) = 6 * n := by
      rw [Nat.add_assoc (3 * (2 * n - 2 - h)) h (6 + 2 * h),
          Nat.add_comm h (6 + 2 * h), Nat.add_assoc 6 (2 * h) h]
      have h3h : 2 * h + h = 3 * h := by
        have ha : 2 * h + 1 * h = (2 + 1) * h := (Nat.add_mul 2 1 h).symm
        rw [Nat.one_mul] at ha
        exact ha
      rw [h3h, ← Nat.mul_add 3 2 h]
      exact hrhs
    rw [hl, hr]
  exact Nat.add_right_cancel heq

theorem tri_euler_sphere_v_e_f (n h : Nat) (hn : h <= n) (hh : 3 <= h) :
    n + (triFaceCount n h + 1) = triEdgeCount n h + 2 := by
  -- Use 2 * LHS = 2 * RHS from euler_deg_sum_identity + unfold!
  -- Actually simpler: 3n - 3 - h + 2 = 3n - (1 + h), n + (2n - 2 - h + 1) = 3n - (1 + h)!
  unfold triFaceCount triEdgeCount
  have h1 : n + (2 * n - 2 - h + 1) = 3 * n - (1 + h) := by
    have h2 : 2 + h <= 2 * n := by
      have ha : 2 + h <= 2 + n := Nat.add_le_add_left hn 2
      have hc : 3 <= n := Nat.le_trans hh hn
      have hb : 2 + n <= 2 * n := by
        have hd : 2 <= n := Nat.le_trans (by decide : 2 <= 3) hc
        have he : 2 + n <= n + n := Nat.add_le_add_right hd n
        have hf : n + n = 2 * n := by
          have hg : 1 * n + 1 * n = (1 + 1) * n := (Nat.add_mul 1 1 n).symm
          rw [Nat.one_mul] at hg
          exact hg
        exact Nat.le_trans he (Nat.le_of_eq hf)
      exact Nat.le_trans ha hb
    have hsub : 2 * n - 2 - h = 2 * n - (2 + h) := Nat.sub_sub (2 * n) 2 h
    rw [hsub]
    have h1h : 1 <= 2 + h := Nat.le_trans (by decide : 1 <= 2) (Nat.le_add_right 2 h)
    have hge1 : 1 <= 2 * n - (2 + h) + 1 := Nat.le_add_left 1 _
    have hs1 : (2 * n - (2 + h) + 1) + (1 + h) = 2 * n := by
      rw [Nat.add_assoc (2 * n - (2 + h)) 1 (1 + h), ← Nat.add_assoc 1 1 h]
      exact Nat.sub_add_cancel h2
    have hfin : (n + (2 * n - (2 + h) + 1)) + (1 + h) = 3 * n := by
      rw [Nat.add_assoc n (2 * n - (2 + h) + 1) (1 + h), hs1]
      have ha : 1 * n + 2 * n = (1 + 2) * n := (Nat.add_mul 1 2 n).symm
      rw [Nat.one_mul] at ha
      exact ha
    have _ := h1h
    have _ := hge1
    rw [← hfin, Nat.add_sub_cancel]
  have h2 : (3 * n - 3 - h) + 2 = 3 * n - (1 + h) := by
    have h3 : 3 + h <= 3 * n := by
      have ha : 3 + h <= 3 + n := Nat.add_le_add_left hn 3
      have hc : 3 <= n := Nat.le_trans hh hn
      have hb : 3 + n <= 3 * n := by
        have he : 2 * 3 <= 2 * n := Nat.mul_le_mul_left 2 hc
        have hd : 3 + n <= 2 * n + n := Nat.add_le_add_right (Nat.le_trans (by decide : 3 <= 2 * 3) he) n
        have hf : 2 * n + n = 3 * n := by
          have hg : 2 * n + 1 * n = (2 + 1) * n := (Nat.add_mul 2 1 n).symm
          rw [Nat.one_mul] at hg
          exact hg
        exact Nat.le_trans hd (Nat.le_of_eq hf)
      exact Nat.le_trans ha hb
    rw [Nat.sub_sub (3 * n) 3 h]
    have h1n : 1 + h <= 3 * n :=
      Nat.le_trans (Nat.add_le_add_right (by decide : 1 <= 3) h) h3
    have hadd : (3 * n - (3 + h) + 2) + (1 + h) = (3 * n - (1 + h)) + (1 + h) := by
      rw [Nat.add_assoc (3 * n - (3 + h)) 2 (1 + h), ← Nat.add_assoc 2 1 h]
      rw [Nat.sub_add_cancel h3, Nat.sub_add_cancel h1n]
    exact Nat.add_right_cancel hadd
  rw [h1, h2]

theorem edge_count_monotone_n (n1 n2 h : Nat) (hn : n1 <= n2) :
    triEdgeCount n1 h <= triEdgeCount n2 h := by
  unfold triEdgeCount
  exact Nat.sub_le_sub_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 3 hn) 3) h

theorem edge_count_antitone_h (n h1 h2 : Nat) (hh : h1 <= h2) :
    triEdgeCount n h2 <= triEdgeCount n h1 := by
  unfold triEdgeCount
  exact Nat.sub_le_sub_left hh (3 * n - 3)

theorem face_count_monotone_n (n1 n2 h : Nat) (hn : n1 <= n2) :
    triFaceCount n1 h <= triFaceCount n2 h := by
  unfold triFaceCount
  exact Nat.sub_le_sub_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 hn) 2) h

theorem face_count_pos (n h : Nat) (hn : h <= n) (hh : 3 <= h) :
    1 <= triFaceCount n h := by
  unfold triFaceCount
  have h2n : 2 + h <= 2 * n := by
    have hc : 3 <= n := Nat.le_trans hh hn
    have hd : 2 + h <= n + n := Nat.add_le_add (Nat.le_trans (by decide : 2 <= 3) hc) hn
    have he : n + n = 2 * n := by
      have hf : 1 * n + 1 * n = (1 + 1) * n := (Nat.add_mul 1 1 n).symm
      rw [Nat.one_mul] at hf
      exact hf
    exact Nat.le_trans hd (Nat.le_of_eq he)
  have hsub : 2 * n - 2 - h = 2 * n - (2 + h) := Nat.sub_sub (2 * n) 2 h
  rw [hsub]
  -- Actually for h >= 3 and n >= h, 2*n - (2 + h) >= 3 + h - (2 + h) = 1!
  have h3h : 3 + h <= 2 * n := by
    have hc : 3 <= n := Nat.le_trans hh hn
    have hd : 3 + h <= n + n := Nat.add_le_add hc hn
    have he : n + n = 2 * n := by
      have hf : 1 * n + 1 * n = (1 + 1) * n := (Nat.add_mul 1 1 n).symm
      rw [Nat.one_mul] at hf
      exact hf
    exact Nat.le_trans hd (Nat.le_of_eq he)
  have _ := h2n
  exact Nat.le_sub_of_add_le (by rw [← Nat.add_assoc 1 2 h]; exact h3h)

theorem one_chain_strict_span (s c t : Nat) (hs : s < c) (hc : c < t) :
    2 <= twoChainCenterSpan s t := by
  unfold twoChainCenterSpan
  have h2 : s + 2 <= t := Nat.le_trans (Nat.succ_le_succ hs) hc
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm 2 s]; exact h2)

theorem one_chain_center_between (s c t : Nat) (hs : s < c) (hc : c < t) :
    s + 1 <= c ∧ c + 1 <= t :=
  ⟨hs, hc⟩

theorem two_chain_consecutive_centers (c : Nat) :
    c < c + 1 := Nat.lt_succ_self c

theorem sigma_quad_poly_check_zero :
    3 * (4 : Int) * 4 - 24 * 4 - 16 + 3 * (8 * 8 / 3) * 0 = -64 := by decide

theorem sigma_norm_poly_identity :
    (3 * 16 - 24 * 4 - 16 + (3 * 64 * 3) / 9 : Int) = 0 := by decide

theorem rho_rational_bracket_4575 :
    457496 < 457500 := by decide

theorem planar_norm_factor_two_sq :
    457497 * 141422 < 64701000000 := by decide

theorem triangle_hull_min_verts :
    triFaceCount 3 3 = 1 := by decide

theorem triangle_hull_min_edges :
    triEdgeCount 3 3 = 3 := by decide

theorem square_tri_edges :
    triEdgeCount 4 4 = 5 := by decide

theorem square_tri_faces :
    triFaceCount 4 4 = 2 := by decide

theorem pentagon_tri_faces :
    triFaceCount 5 5 = 3 := by decide

end EuclideanMwtApproximationTriangulation
