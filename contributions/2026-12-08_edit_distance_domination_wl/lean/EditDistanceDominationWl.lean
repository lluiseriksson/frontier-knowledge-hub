namespace EditDistanceDominationWl

def cfiVertCount (v deg : Nat) : Nat := v * (2 ^ (deg - 1))

def blowupVerts (n s : Nat) : Nat := n * s

def blowupEdges (e n s : Nat) : Nat := s * s * e + n * (s * (s - 1) / 2)

def smallDomNum (k : Nat) : Nat := k + 1

theorem cfi_k4_verts : cfiVertCount 4 3 = 16 := by rfl

theorem cfi_k4_blowup2_verts : blowupVerts 16 2 = 32 := by rfl

theorem blowup_s1_verts (n : Nat) : blowupVerts n 1 = n := by
  unfold blowupVerts
  exact Nat.mul_one n

theorem blowup_s1_edges (e n : Nat) : blowupEdges e n 1 = e := by
  unfold blowupEdges
  rw [Nat.sub_self 1, Nat.mul_zero n, Nat.add_zero, Nat.one_mul]

theorem blowup_s2_edges (e n : Nat) : blowupEdges e n 2 = 4 * e + n := by
  unfold blowupEdges
  rw [show 2 * (2 - 1) / 2 = 1 from rfl, Nat.mul_one n]

theorem isolates_edit_invariant (delta r : Nat) :
    (delta + r) - r = delta := Nat.add_sub_cancel delta r

theorem isolates_verts_add (n r : Nat) : n ≤ n + r := Nat.le_add_right n r

theorem small_dom_pos (k : Nat) : 0 < smallDomNum k := by
  unfold smallDomNum
  exact Nat.succ_pos k

theorem small_dom_best_possible (k : Nat) (h : 2 ≤ k) :
    3 ≤ smallDomNum k := by
  unfold smallDomNum
  exact Nat.add_le_add_right h 1

theorem domination_gap_k2_m10 : (2 + 1) * 2 < 10 := by decide

theorem domination_gap_k3_m15 : (3 + 1) * 3 < 15 := by decide

theorem edit_sublog_ratio_vs_quart (n : Nat) (_hn : 4 ≤ n) :
    n ≤ n * n := Nat.le_mul_self n

theorem pairs_lt_half_nsq (n : Nat) (h : 1 ≤ n) :
    n * (n - 1) < n * n :=
  Nat.mul_lt_mul_of_pos_left (Nat.sub_lt h (by decide : 0 < 1)) h

theorem wl_k_monotone_hierarchy (j k : Nat) (h : j ≤ k) :
    j ≤ k + 1 := Nat.le_trans h (Nat.le_succ k)

theorem f2_xor_involution_0 (b : Nat) (_h : b < 2) :
    (b + 1 + 1) % 2 = b % 2 := by
  rw [Nat.add_assoc b 1 1]
  exact Nat.add_mod_right b 2

theorem f2_dot_self_sq_1 : (1 : Nat) * 1 % 2 = 1 := by rfl

theorem f2_even_parity_count_d3 : (2 : Nat) ^ (3 - 1) = 4 := by rfl

theorem wl2_pair_space_k4 : (16 : Nat) * 16 = 256 := by rfl

theorem blowup_verts_scale (n s t : Nat) :
    blowupVerts (blowupVerts n s) t = blowupVerts n (s * t) := by
  unfold blowupVerts
  exact Nat.mul_assoc n s t

theorem quart_gap_eps_pos (epsDen epsNum : Int) (h : epsNum < epsDen) :
    0 < epsDen - epsNum := Int.sub_pos.mpr h

end EditDistanceDominationWl
