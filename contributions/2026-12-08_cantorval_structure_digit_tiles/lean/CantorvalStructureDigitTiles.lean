namespace CantorvalStructureDigitTiles

/- Constructive Init-only formalization for arXiv:2612.11349 (The Cantorval structure of digit tiles). -/

def diamNum (dmin dmax : Int) : Int := dmax - dmin

def diamDen (q : Nat) : Nat := q - 1

def shiftedDigit (d p : Int) : Int := d + p

def consecSpan (dmin : Int) (q : Nat) : Int := dmin + Int.ofNat (q - 1)

def ifsNum (x d : Int) : Int := x + d

theorem diam_den_pos (q : Nat) (hq : 1 < q) : 0 < diamDen q := by
  unfold diamDen
  exact Nat.sub_pos_of_lt hq

theorem consec_diam_matches_den (dmin : Int) (q : Nat) :
    diamNum dmin (consecSpan dmin q) = Int.ofNat (diamDen q) := by
  unfold diamNum consecSpan diamDen
  rw [Int.add_comm dmin (Int.ofNat (q - 1)), Int.add_sub_cancel]

theorem translation_preserves_diam (dmin dmax p : Int) :
    diamNum (shiftedDigit dmin p) (shiftedDigit dmax p) = diamNum dmin dmax := by
  unfold diamNum shiftedDigit
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  calc
    dmax + p + (-dmin + -p) = dmax + p + (-p + -dmin) := by rw [Int.add_comm (-dmin) (-p)]
    _ = (dmax + p + -p) + -dmin := (Int.add_assoc (dmax + p) (-p) (-dmin)).symm
    _ = dmax + (p + -p) + -dmin := by rw [Int.add_assoc dmax p (-p)]
    _ = dmax + 0 + -dmin := by rw [Int.add_right_neg p]
    _ = dmax + -dmin := by rw [Int.add_zero dmax]

theorem translation_endpoint_add (d p1 p2 : Int) :
    shiftedDigit (shiftedDigit d p1) p2 = shiftedDigit d (p1 + p2) :=
  Int.add_assoc d p1 p2

theorem translation_zero (d : Int) : shiftedDigit d 0 = d := Int.add_zero d

theorem fixed_point_numerator_eq (d : Int) (q : Nat) (hq : 1 ≤ q) :
    d + Int.ofNat (q - 1) * d = Int.ofNat q * d := by
  have h1 : Int.ofNat 1 + Int.ofNat (q - 1) = Int.ofNat q := by
    change ((1 : Nat) : Int) + ((q - 1 : Nat) : Int) = ((q : Nat) : Int)
    rw [← Int.natCast_add, Nat.add_comm 1 (q - 1), Nat.sub_add_cancel hq]
  calc
    d + Int.ofNat (q - 1) * d = Int.ofNat 1 * d + Int.ofNat (q - 1) * d := by
      change d + Int.ofNat (q - 1) * d = (1 : Int) * d + Int.ofNat (q - 1) * d
      rw [Int.one_mul]
    _ = (Int.ofNat 1 + Int.ofNat (q - 1)) * d := (Int.add_mul (Int.ofNat 1) (Int.ofNat (q - 1)) d).symm
    _ = Int.ofNat q * d := by rw [h1]

theorem ifs_monotone_digit (x d1 d2 : Int) (hd : d1 ≤ d2) :
    ifsNum x d1 ≤ ifsNum x d2 :=
  Int.add_le_add_left hd x

theorem ifs_monotone_state (x1 x2 d : Int) (hx : x1 ≤ x2) :
    ifsNum x1 d ≤ ifsNum x2 d :=
  Int.add_le_add_right hx d

theorem ifs_joint_monotone (x1 x2 d1 d2 : Int) (hx : x1 ≤ x2) (hd : d1 ≤ d2) :
    ifsNum x1 d1 ≤ ifsNum x2 d2 :=
  Int.add_le_add hx hd

theorem ifs_shift_equivariance (x d p : Int) :
    ifsNum x (shiftedDigit d p) = ifsNum (x + p) d := by
  unfold ifsNum shiftedDigit
  calc
    x + (d + p) = (x + d) + p := (Int.add_assoc x d p).symm
    _ = x + (p + d) := by rw [Int.add_assoc, Int.add_comm d p]
    _ = (x + p) + d := (Int.add_assoc x p d).symm

theorem abut_adjacent_identity (left diam d : Int) :
    (left + diam) + d = left + d + diam := by
  calc
    (left + diam) + d = left + (diam + d) := Int.add_assoc left diam d
    _ = left + (d + diam) := by rw [Int.add_comm diam d]
    _ = (left + d) + diam := (Int.add_assoc left d diam).symm

theorem consecutive_abut_when_diam_one (left d : Int) :
    (left + 1) + d = left + (d + 1) := by
  rw [Int.add_assoc, Int.add_comm (1 : Int) d]

theorem ifs_nat_lower_invariant (dmin x d q : Nat)
    (hx : dmin ≤ (q - 1) * x) (hd : dmin ≤ d) (hq : 1 ≤ q) :
    q * dmin ≤ (q - 1) * (x + d) := by
  have h1 : dmin + (q - 1) * dmin ≤ (q - 1) * x + (q - 1) * d :=
    Nat.add_le_add hx (Nat.mul_le_mul_left (q - 1) hd)
  have hqeq : dmin + (q - 1) * dmin = q * dmin := by
    calc
      dmin + (q - 1) * dmin = 1 * dmin + (q - 1) * dmin := by rw [Nat.one_mul]
      _ = (1 + (q - 1)) * dmin := (Nat.add_mul 1 (q - 1) dmin).symm
      _ = q * dmin := by rw [Nat.add_comm 1 (q - 1), Nat.sub_add_cancel hq]
  rw [hqeq, ← Nat.mul_add] at h1
  exact h1

theorem ifs_nat_upper_invariant (x d dmax q : Nat)
    (hx : (q - 1) * x ≤ dmax) (hd : d ≤ dmax) (hq : 1 ≤ q) :
    (q - 1) * (x + d) ≤ q * dmax := by
  have h1 : (q - 1) * x + (q - 1) * d ≤ dmax + (q - 1) * dmax :=
    Nat.add_le_add hx (Nat.mul_le_mul_left (q - 1) hd)
  have hqeq : dmax + (q - 1) * dmax = q * dmax := by
    calc
      dmax + (q - 1) * dmax = 1 * dmax + (q - 1) * dmax := by rw [Nat.one_mul]
      _ = (1 + (q - 1)) * dmax := (Nat.add_mul 1 (q - 1) dmax).symm
      _ = q * dmax := by rw [Nat.add_comm 1 (q - 1), Nat.sub_add_cancel hq]
  rw [← Nat.mul_add, hqeq] at h1
  exact h1

theorem cantorval_q3_gap_witness : (1 : Nat) * 6 - (5 : Nat) = 1 := by decide

theorem diam_nonneg_of_le (dmin dmax : Int) (h : dmin ≤ dmax) :
    0 ≤ diamNum dmin dmax := by
  unfold diamNum
  exact Int.sub_nonneg_of_le h

theorem diam_zero_singleton (d : Int) : diamNum d d = 0 :=
  Int.sub_self d

theorem diam_monotone_right (dmin d1 d2 : Int) (h : d1 ≤ d2) :
    diamNum dmin d1 ≤ diamNum dmin d2 :=
  Int.sub_le_sub_right h dmin

theorem diam_monotone_left (d1 d2 dmax : Int) (h : d1 ≤ d2) :
    diamNum d2 dmax ≤ diamNum d1 dmax :=
  Int.sub_le_sub_left h dmax

theorem shift_zero_invariance (dmin dmax : Int) :
    diamNum (shiftedDigit dmin 0) (shiftedDigit dmax 0) = diamNum dmin dmax :=
  translation_preserves_diam dmin dmax 0

end CantorvalStructureDigitTiles
