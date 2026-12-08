/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11248
  Xing, Men, Stichel, Yu, Chen, Zhou, Nandi, Zhou & Gong — TunnelWeave Partition & AM-GM
  (20 theorems, Init-only).
-/

namespace TunnelWeaveTokenSequencePartition

def seqTot (lPre lz lPost : Int) : Int := lPre + lz + lz + lPost

def seqCompact (lPre lz lPost : Int) : Int := lPre + 2 * lz + lPost

def amgmSlack (a b : Int) : Int := (a + b) * (a + b) - 4 * (a * b)

theorem tw_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem seqTot_eq_compact (lPre lz lPost : Int) :
    seqTot lPre lz lPost = seqCompact lPre lz lPost := by
  unfold seqTot seqCompact
  rw [Int.add_assoc lPre lz lz, Int.two_mul lz]

theorem seqTot_nonneg {lPre lz lPost : Int} (h1 : 0 <= lPre) (h2 : 0 <= lz) (h3 : 0 <= lPost) :
    0 <= seqTot lPre lz lPost := by
  rw [seqTot_eq_compact]
  unfold seqCompact
  exact Int.add_nonneg
    (Int.add_nonneg h1 (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) h2))
    h3

theorem seqTot_ge_dual {lPre lz lPost : Int} (h1 : 0 <= lPre) (h3 : 0 <= lPost) :
    2 * lz <= seqTot lPre lz lPost := by
  rw [seqTot_eq_compact]
  unfold seqCompact
  exact Int.le_trans (Int.le_add_of_nonneg_left h1) (Int.le_add_of_nonneg_right h3)

theorem seqTot_mono_lz {lPre z1 z2 lPost : Int} (h : z1 <= z2) :
    seqTot lPre z1 lPost <= seqTot lPre z2 lPost := by
  rw [seqTot_eq_compact, seqTot_eq_compact]
  unfold seqCompact
  exact Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 2))) lPre)
    lPost

theorem seqTot_zero_prompt (lz : Int) : seqTot 0 lz 0 = 2 * lz := by
  rw [seqTot_eq_compact]
  unfold seqCompact
  rw [Int.zero_add, Int.add_zero]

theorem amgmSlack_eq_diff_sq (a b : Int) : amgmSlack a b = (a - b) * (a - b) := by
  unfold amgmSlack
  have hsum : (a - b) * (a - b) + 4 * (a * b) = (a + b) * (a + b) := by
    rw [@Int.sub_eq_add_neg a b, Int.add_mul a (-b) (a + -b)]
    rw [Int.mul_add a a (-b), Int.mul_add (-b) a (-b)]
    rw [Int.mul_neg a b, Int.neg_mul b a, Int.neg_mul_neg b b, Int.mul_comm b a]
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    have h4 : 4 * (a * b) = (a * b + a * b) + (a * b + a * b) := by
      rw [show (4 : Int) = (1 + 1) + (1 + 1) from rfl, Int.add_mul (1 + 1) (1 + 1) (a * b)]
      rw [Int.add_mul 1 1 (a * b), Int.one_mul]
    rw [h4]
    rw [Int.add_assoc (a * a + -(a * b)) (-(a * b) + b * b) ((a * b + a * b) + (a * b + a * b))]
    rw [Int.add_comm (-(a * b) + b * b) ((a * b + a * b) + (a * b + a * b))]
    rw [<- Int.add_assoc ((a * b + a * b) + (a * b + a * b)) (-(a * b)) (b * b)]
    rw [Int.add_assoc (a * b + a * b) (a * b + a * b) (-(a * b))]
    rw [Int.add_assoc (a * b) (a * b) (-(a * b)), Int.add_right_neg, Int.add_zero]
    rw [Int.add_comm (a * b + a * b) (a * b)]
    rw [Int.add_assoc (a * b) (a * b + a * b) (b * b)]
    rw [Int.add_assoc (a * a) (-(a * b)) (a * b + ((a * b + a * b) + b * b))]
    rw [<- Int.add_assoc (-(a * b)) (a * b) ((a * b + a * b) + b * b), Int.add_left_neg, Int.zero_add]
    rw [Int.add_assoc (a * b) (a * b) (b * b), <- Int.add_assoc (a * a) (a * b) (a * b + b * b)]
  rw [<- hsum, Int.add_sub_cancel]

theorem amgmSlack_nonneg (a b : Int) : 0 <= amgmSlack a b := by
  rw [amgmSlack_eq_diff_sq]
  exact tw_sq_nonneg (a - b)

theorem amgm_ineq (a b : Int) : 4 * (a * b) <= (a + b) * (a + b) :=
  Int.le_of_sub_nonneg (amgmSlack_nonneg a b)

theorem amgmSlack_diag (a : Int) : amgmSlack a a = 0 := by
  rw [amgmSlack_eq_diff_sq, Int.sub_self, Int.mul_zero]

theorem amgmSlack_symm (a b : Int) : amgmSlack a b = amgmSlack b a := by
  rw [amgmSlack_eq_diff_sq a b, amgmSlack_eq_diff_sq b a]
  rw [<- Int.neg_sub a b, Int.neg_mul_neg]

theorem amgmSlack_shift (a b c : Int) : amgmSlack (a + c) (b + c) = amgmSlack a b := by
  rw [amgmSlack_eq_diff_sq, amgmSlack_eq_diff_sq, Int.add_sub_add_right]

theorem amgmSlack_neg (a b : Int) : amgmSlack (-a) (-b) = amgmSlack a b := by
  rw [amgmSlack_eq_diff_sq, amgmSlack_eq_diff_sq]
  rw [@Int.sub_eq_add_neg (-a) (-b), <- @Int.neg_add a (-b), Int.neg_mul_neg, <- @Int.sub_eq_add_neg a b]

theorem amgmSlack_zero_right (a : Int) : amgmSlack a 0 = a * a := by
  rw [amgmSlack_eq_diff_sq, Int.sub_zero]

theorem amgmSlack_zero_left (b : Int) : amgmSlack 0 b = b * b := by
  rw [amgmSlack_eq_diff_sq, Int.zero_sub, Int.neg_mul_neg]

theorem amgm_square_ge_four_prod (a b : Int) : 0 <= (a + b) * (a + b) - 4 * (a * b) :=
  amgmSlack_nonneg a b

theorem seqTot_add_lz (lPre z1 z2 lPost : Int) :
    seqTot lPre (z1 + z2) lPost = seqTot lPre z1 lPost + 2 * z2 := by
  rw [seqTot_eq_compact, seqTot_eq_compact]
  unfold seqCompact
  rw [Int.mul_add 2 z1 z2, <- Int.add_assoc lPre (2 * z1) (2 * z2)]
  rw [Int.add_assoc (lPre + 2 * z1) (2 * z2) lPost, Int.add_comm (2 * z2) lPost]
  rw [<- Int.add_assoc (lPre + 2 * z1) lPost (2 * z2)]

theorem seqTot_sample : seqTot 16 256 32 = 560 := rfl

theorem amgmSlack_sample : amgmSlack 256 64 = 36864 := rfl

theorem amgmSlack_diag_sample : amgmSlack 128 128 = 0 := rfl

end TunnelWeaveTokenSequencePartition
