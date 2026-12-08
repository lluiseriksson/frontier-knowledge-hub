namespace ReversingPilesAdjacentTranspositions

/- Constructive Init-only formalization for arXiv:2612.11309 (OEIS A013927 / Reversing piles). -/

def winklerNum (n : Nat) : Nat := n * (2 * n - 1)
def ceilDiv3 (x : Nat) : Nat := (x + 2) / 3
def winklerBound (n : Nat) : Nat := ceilDiv3 (winklerNum n)
def twiceDeltaPsi (lz2 lw2 : Int) : Int := (-6 : Int) + lz2 + lw2

theorem winkler_num_zero : winklerNum 0 = 0 := rfl

theorem winkler_num_two : winklerNum 2 = 6 := by decide

theorem winkler_bound_two : winklerBound 2 = 2 := by decide

theorem winkler_bound_three : winklerBound 3 = 5 := by decide

theorem winkler_bound_four : winklerBound 4 = 10 := by decide

theorem winkler_num_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    winklerNum n1 ≤ winklerNum n2 := by
  unfold winklerNum
  exact Nat.mul_le_mul h (Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 1)

theorem ceil_div3_monotone (x1 x2 : Nat) (h : x1 ≤ x2) :
    ceilDiv3 x1 ≤ ceilDiv3 x2 := by
  unfold ceilDiv3
  exact Nat.div_le_div_right (Nat.add_le_add_right h 2)

theorem winkler_bound_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    winklerBound n1 ≤ winklerBound n2 :=
  ceil_div3_monotone (winklerNum n1) (winklerNum n2) (winkler_num_monotone n1 n2 h)

theorem winkler_div3_exact (q : Nat) : winklerNum (3 * q) = 3 * (q * (6 * q - 1)) := by
  unfold winklerNum
  have h1 : 2 * (3 * q) - 1 = 6 * q - 1 := by
    rw [← Nat.mul_assoc 2 3 q]
  rw [h1, Nat.mul_assoc 3 q (6 * q - 1)]

theorem winkler_mod2_div3_exact (q : Nat) :
    winklerNum (3 * q + 2) = 3 * ((3 * q + 2) * (2 * q + 1)) := by
  unfold winklerNum
  have h1 : 2 * (3 * q + 2) - 1 = 3 * (2 * q + 1) := by
    rw [Nat.mul_add, ← Nat.mul_assoc 2 3 q]
    have h4 : 2 * 2 = 4 := rfl
    rw [h4]
    have h6 : 6 * q + 4 - 1 = 6 * q + 3 := rfl
    rw [h6, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc 3 2 q]
  rw [h1, Nat.mul_left_comm (3 * q + 2) 3 (2 * q + 1)]

theorem two_cards_comb_identity (n : Nat) :
    2 * winklerNum n = (2 * n) * (2 * n - 1) := by
  unfold winklerNum
  exact (Nat.mul_assoc 2 n (2 * n - 1)).symm

theorem twice_delta_psi_le_neg_two (lz2 lw2 : Int) (hz : lz2 ≤ 2) (hw : lw2 ≤ 2) :
    twiceDeltaPsi lz2 lw2 ≤ -2 := by
  unfold twiceDeltaPsi
  have hsum : (-6 : Int) + lz2 + lw2 ≤ (-6 : Int) + 2 + 2 :=
    Int.add_le_add (Int.add_le_add_left hz (-6)) hw
  exact Int.le_trans hsum (by decide : (-6 : Int) + 2 + 2 ≤ -2)

theorem twice_delta_psi_ge_neg_six (lz2 lw2 : Int) (hz : 0 ≤ lz2) (hw : 0 ≤ lw2) :
    -6 ≤ twiceDeltaPsi lz2 lw2 := by
  unfold twiceDeltaPsi
  have h1 : (-6 : Int) ≤ (-6 : Int) + lz2 := by
    have h0 := Int.add_le_add_left hz (-6 : Int)
    rw [Int.add_zero] at h0
    exact h0
  have h2 : (-6 : Int) + lz2 ≤ (-6 : Int) + lz2 + lw2 := by
    have h0 := Int.add_le_add_left hw ((-6 : Int) + lz2)
    rw [Int.add_zero] at h0
    exact h0
  exact Int.le_trans h1 h2

theorem twice_delta_psi_monotone_left (lz1 lz2 lw2 : Int) (h : lz1 ≤ lz2) :
    twiceDeltaPsi lz1 lw2 ≤ twiceDeltaPsi lz2 lw2 := by
  unfold twiceDeltaPsi
  exact Int.add_le_add_right (Int.add_le_add_left h (-6)) lw2

theorem twice_delta_psi_symm (a b : Int) :
    twiceDeltaPsi a b = twiceDeltaPsi b a := by
  unfold twiceDeltaPsi
  rw [Int.add_assoc (-6) a b, Int.add_comm a b, ← Int.add_assoc (-6) b a]

theorem perfect_move_preserves_sum (l h l' h' : Nat) :
    (l + h) + (l' + h') = (l' + l) + (h' + h) := by
  calc
    (l + h) + (l' + h') = l + (h + (l' + h')) := Nat.add_assoc l h (l' + h')
    _ = l + ((l' + h') + h) := by rw [Nat.add_comm h (l' + h')]
    _ = l + (l' + (h' + h)) := by rw [Nat.add_assoc l' h' h]
    _ = (l + l') + (h' + h) := (Nat.add_assoc l l' (h' + h)).symm
    _ = (l' + l) + (h' + h) := by rw [Nat.add_comm l l']

theorem perfect_move_left_ordered (l h l' : Nat) (h1 : l' < l) (h2 : l < h) :
    l' < h := Nat.lt_trans h1 h2

theorem perfect_move_right_ordered (l' h' h : Nat) (h1 : l' < h') (h2 : h' < h) :
    l' < h := Nat.lt_trans h1 h2

theorem winkler_pos_for_ge2 (n : Nat) (hn : 2 ≤ n) : 0 < winklerNum n := by
  unfold winklerNum
  have hnpos : 0 < n := Nat.lt_of_lt_of_le (by decide : 0 < 2) hn
  have hm : 3 ≤ 2 * n - 1 := by
    have h4 : 4 ≤ 2 * n := Nat.mul_le_mul_left 2 hn
    exact Nat.le_sub_of_add_le h4
  exact Nat.mul_pos hnpos (Nat.lt_of_lt_of_le (by decide : 0 < 3) hm)

theorem winkler_bound_twenty_seven : winklerBound 27 = 477 := by decide

end ReversingPilesAdjacentTranspositions
