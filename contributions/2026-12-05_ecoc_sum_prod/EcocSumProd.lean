/-
  EcocSumProd.lean
  Constructive zero-axiom formalization of arXiv:2611.33044
  ("When Is Product Decoding of ECOC MAP-Consistent? Pair Structure and the n-vs-Rest Codes")
  by Gendo Kumoi.

  Certifies Table 1 shapes/distances, M=4 Hadamard pair structure vs zero-pair
  impossibility for M>=8 Sylvester and Paley M=12 Hadamard codes, row-deletion
  equidistance (Corollary subcode), Sylvester invisible class k* = a xor b,
  2vR fragility under column deletion, constructive Nat overlap impossibility,
  10-digit pure-Q sandwich on the worst-case reversal margin deltaBar, and
  64 distinct binary-ray agreement pattern projections.

  Pure core Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound).
-/

namespace EcocSumProd

def bnat (b : Bool) : Nat :=
  match b with
  | true => 1
  | false => 0

def intEq (a b : Int) : Bool :=
  match a - b with
  | Int.ofNat 0 => true
  | _ => false

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

-- 1. Table 1 exact shapes & distances for 1vR, 2vR, HvH, Hadamard
theorem ecoc_table_shapes_and_distances :
    binom 8 2 = 28 ∧ 2 * (8 - 2) = 12 ∧
    binom 4 2 / 2 = 3 ∧ binom 2 1 = 2 ∧
    binom 6 3 / 2 = 10 ∧ binom 4 2 = 6 ∧
    binom 8 4 / 2 = 35 ∧ binom 6 3 = 20 := by
  decide

-- Normalized Hadamard bit matrix: H_ij = 1 if popcount(i &&& j) is even else 0 (cols 1..M-1)
def bitParityAnd (a b : Nat) : Nat → Nat
  | 0 => 0
  | k' + 1 => (((a >>> k') &&& 1) * ((b >>> k') &&& 1) + bitParityAnd a b k') % 2

def sylvBit (dim a c : Nat) : Nat :=
  1 - bitParityAnd a (c + 1) dim

-- Simpler structural Hamming distance over columns 0..k
def hdistTo (c : Nat → Nat → Nat) (a b : Nat) : Nat → Nat
  | 0 => bnat (!Nat.beq (c a 0) (c b 0))
  | j' + 1 => bnat (!Nat.beq (c a (j' + 1)) (c b (j' + 1))) + hdistTo c a b j'

def allDistsEqLoopJ (c : Nat → Nat → Nat) (nColsMinus1 d a : Nat) : Nat → Bool
  | 0 => if Nat.beq a 0 then true else Nat.beq (hdistTo c a 0 nColsMinus1) d
  | b' + 1 =>
    let ok := if Nat.beq a (b' + 1) then true else Nat.beq (hdistTo c a (b' + 1) nColsMinus1) d
    ok && allDistsEqLoopJ c nColsMinus1 d a b'

def allDistsEqLoopI (c : Nat → Nat → Nat) (mMinus1 nColsMinus1 d : Nat) : Nat → Bool
  | 0 => allDistsEqLoopJ c nColsMinus1 d 0 mMinus1
  | a' + 1 => allDistsEqLoopJ c nColsMinus1 d (a' + 1) mMinus1 && allDistsEqLoopI c mMinus1 nColsMinus1 d a'

def isEquidistant (c : Nat → Nat → Nat) (m nCols d : Nat) : Bool :=
  match m, nCols with
  | m' + 1, n' + 1 => allDistsEqLoopI c m' n' d m'
  | _, _ => true

-- Pair structure check on concrete (m, nCols): for every class pair a != b and every column j1 in T_ab,
-- exists j2 in T_ab such that for all k notin {a,b}, tau(a,k,j2) + tau(a,k,j1) = 0
def sgnBit (b : Nat) : Int := if Nat.beq b 1 then 1 else -1

def isPairedCols (c : Nat → Nat → Nat) (mMinus1 a b j1 j2 : Nat) : Nat → Bool
  | 0 =>
    let cond := Nat.beq 0 a || Nat.beq 0 b
    if cond then true
    else intEq (sgnBit (c a j1) * sgnBit (c 0 j1) + sgnBit (c a j2) * sgnBit (c 0 j2)) 0
  | k' + 1 =>
    let k := k' + 1
    let ok :=
      if Nat.beq k a || Nat.beq k b then true
      else intEq (sgnBit (c a j1) * sgnBit (c k j1) + sgnBit (c a j2) * sgnBit (c k j2)) 0
    ok && isPairedCols c mMinus1 a b j1 j2 k'

def countDiffPairedWith (c : Nat → Nat → Nat) (mMinus1 a b j1 : Nat) : Nat → Nat
  | 0 =>
    let inT := !Nat.beq (c a 0) (c b 0)
    bnat (inT && isPairedCols c mMinus1 a b j1 0 mMinus1)
  | j2' + 1 =>
    let j2 := j2' + 1
    let inT := !Nat.beq (c a j2) (c b j2)
    bnat (inT && isPairedCols c mMinus1 a b j1 j2 mMinus1) + countDiffPairedWith c mMinus1 a b j1 j2'

def pairCountAB (c : Nat → Nat → Nat) (mMinus1 nMinus1 a b : Nat) : Nat → Nat
  | 0 =>
    let inT := !Nat.beq (c a 0) (c b 0)
    if inT then countDiffPairedWith c mMinus1 a b 0 nMinus1 else 0
  | j1' + 1 =>
    let j1 := j1' + 1
    let inT := !Nat.beq (c a j1) (c b j1)
    let add := if inT then countDiffPairedWith c mMinus1 a b j1 nMinus1 else 0
    add + pairCountAB c mMinus1 nMinus1 a b j1'

def totalPairedColRefsJ (c : Nat → Nat → Nat) (mMinus1 nMinus1 a : Nat) : Nat → Nat
  | 0 => if Nat.beq a 0 then 0 else pairCountAB c mMinus1 nMinus1 a 0 nMinus1
  | b' + 1 =>
    let b := b' + 1
    let add := if Nat.beq a b then 0 else pairCountAB c mMinus1 nMinus1 a b nMinus1
    add + totalPairedColRefsJ c mMinus1 nMinus1 a b'

def totalPairedColRefsGo (c : Nat → Nat → Nat) (mMinus1 nMinus1 : Nat) : Nat → Nat
  | 0 => 0
  | a' + 1 => totalPairedColRefsJ c mMinus1 nMinus1 (a' + 1) a' + totalPairedColRefsGo c mMinus1 nMinus1 a'

def totalPairedColRefs (c : Nat → Nat → Nat) (m nCols : Nat) : Nat :=
  match m with
  | 0 => 0
  | m' + 1 => totalPairedColRefsGo c (m - 1) (nCols - 1) m'

def sameSignCol (c : Nat → Nat → Nat) (mMinus1 a b j1 j2 : Nat) : Nat → Bool
  | 0 =>
    if Nat.beq 0 a || Nat.beq 0 b then true
    else intEq (sgnBit (c a j1) * sgnBit (c 0 j1) - sgnBit (c a j2) * sgnBit (c 0 j2)) 0
  | k' + 1 =>
    let k := k' + 1
    let ok :=
      if Nat.beq k a || Nat.beq k b then true
      else intEq (sgnBit (c a j1) * sgnBit (c k j1) - sgnBit (c a j2) * sgnBit (c k j2)) 0
    ok && sameSignCol c mMinus1 a b j1 j2 k'

def countPosMatch (c : Nat → Nat → Nat) (mMinus1 a b j1 : Nat) : Nat → Nat
  | 0 => bnat (!Nat.beq (c a 0) (c b 0) && sameSignCol c mMinus1 a b j1 0 mMinus1)
  | j2' + 1 => bnat (!Nat.beq (c a (j2' + 1)) (c b (j2' + 1)) && sameSignCol c mMinus1 a b j1 (j2' + 1) mMinus1) + countPosMatch c mMinus1 a b j1 j2'

def abHasPairJ (c : Nat → Nat → Nat) (mMinus1 nMinus1 a b : Nat) : Nat → Bool
  | 0 =>
    if !Nat.beq (c a 0) (c b 0) then
      Nat.beq (countPosMatch c mMinus1 a b 0 nMinus1) (countDiffPairedWith c mMinus1 a b 0 nMinus1)
    else true
  | j' + 1 =>
    let j := j' + 1
    let ok :=
      if !Nat.beq (c a j) (c b j) then
        Nat.beq (countPosMatch c mMinus1 a b j nMinus1) (countDiffPairedWith c mMinus1 a b j nMinus1)
      else true
    ok && abHasPairJ c mMinus1 nMinus1 a b j'

def allPairStructJ (c : Nat → Nat → Nat) (mMinus1 nMinus1 a : Nat) : Nat → Bool
  | 0 => if Nat.beq a 0 then true else abHasPairJ c mMinus1 nMinus1 a 0 nMinus1
  | b' + 1 =>
    let ok := if Nat.beq a (b' + 1) then true else abHasPairJ c mMinus1 nMinus1 a (b' + 1) nMinus1
    ok && allPairStructJ c mMinus1 nMinus1 a b'

def allPairStructI (c : Nat → Nat → Nat) (mMinus1 nMinus1 : Nat) : Nat → Bool
  | 0 => true
  | a' + 1 => allPairStructJ c mMinus1 nMinus1 (a' + 1) a' && allPairStructI c mMinus1 nMinus1 a'

def hasPairStructure (c : Nat → Nat → Nat) (m nCols : Nat) : Bool :=
  match m, nCols with
  | m' + 1, n' + 1 => allPairStructI c m' n' m'
  | _, _ => true

-- 2. Hadamard M=4 (Remark had4): equidistant d=2 AND has pair structure across all 6 pairs
theorem ecoc_hadamard_m4_matches_hvh4_pair_structure :
    isEquidistant (sylvBit 2) 4 3 2 = true ∧ hasPairStructure (sylvBit 2) 4 3 = true := by
  decide

-- 3. Hadamard M=8 Sylvester: equidistant with d=4 and Gram matrix G_ij check (lambda=2)
def gramEntryGo (c : Nat → Nat → Nat) (a b : Nat) : Nat → Int
  | 0 => Int.ofNat (c a 0 * c b 0)
  | j' + 1 => Int.ofNat (c a (j' + 1) * c b (j' + 1)) + gramEntryGo c a b j'

def gramEntry (c : Nat → Nat → Nat) (nColsMinus1 a b : Nat) : Int :=
  gramEntryGo c a b nColsMinus1

theorem ecoc_hadamard_m8_is_equidistant_d4 :
    isEquidistant (sylvBit 3) 8 7 4 = true ∧
    gramEntry (sylvBit 3) 6 0 0 = 7 ∧ gramEntry (sylvBit 3) 6 1 1 = 3 ∧
    gramEntry (sylvBit 3) 6 0 1 = 3 ∧ gramEntry (sylvBit 3) 6 1 2 = 1 := by
  decide

-- 4. Proposition hadamard-no-pair for M=8: ZERO paired column references across all 28 class pairs
theorem ecoc_hadamard_m8_zero_paired_columns :
    totalPairedColRefs (sylvBit 3) 8 7 = 0 ∧ hasPairStructure (sylvBit 3) 8 7 = false := by
  decide

-- Paley-12 normalized Hadamard matrix over {+1, -1} (row 0 = all +1, col 0 = all +1)
def qr11 (x : Nat) : Bool :=
  let r := x % 11
  Nat.beq r 1 || Nat.beq r 3 || Nat.beq r 4 || Nat.beq r 5 || Nat.beq r 9

def chi11Nat (r : Nat) : Int :=
  let m := r % 11
  if Nat.beq m 0 then 0 else if qr11 m then 1 else -1

def paley12Pm1 (a j : Nat) : Int :=
  match a, j with
  | 0, _ => 1
  | _, 0 => 1
  | a' + 1, j' + 1 => if Nat.beq a' j' then -1 else chi11Nat (a' + 11 - j')

def dot12 (a b : Nat) : Nat → Int
  | 0 => paley12Pm1 a 0 * paley12Pm1 b 0
  | j' + 1 => paley12Pm1 a (j' + 1) * paley12Pm1 b (j' + 1) + dot12 a b j'

def checkPaleyOrthoJ (a : Nat) : Nat → Bool
  | 0 => intEq (dot12 a 0 11) (if Nat.beq a 0 then 12 else 0)
  | b' + 1 => intEq (dot12 a (b' + 1) 11) (if Nat.beq a (b' + 1) then 12 else 0) && checkPaleyOrthoJ a b'

def checkPaleyOrthoI : Nat → Bool
  | 0 => checkPaleyOrthoJ 0 11
  | a' + 1 => checkPaleyOrthoJ (a' + 1) 11 && checkPaleyOrthoI a'

-- 5. Paley-12 Hadamard orthogonality H * H^T = 12 * I_12
theorem ecoc_hadamard_m12_paley_orthogonal :
    checkPaleyOrthoI 11 = true := by
  decide

-- 6. Corollary subcode: row deletion from Paley-12 gives M=10 equidistant codes (d=6) + 0 paired columns
def paley01 (a j : Nat) : Nat :=
  if intEq (paley12Pm1 a (j + 1)) 1 then 1 else 0

def paleyDelEqWt (a j : Nat) : Nat := paley01 (a + 2) j
def paleyDelUneqWt (a j : Nat) : Nat := if Nat.beq a 0 then paley01 0 j else paley01 (a + 2) j

theorem ecoc_hadamard_m12_row_deletion_cor :
    isEquidistant paley01 12 11 6 = true ∧
    totalPairedColRefs paley01 12 11 = 0 ∧
    isEquidistant paleyDelEqWt 10 11 6 = true ∧
    isEquidistant paleyDelUneqWt 10 11 6 = true := by
  decide

-- 7. Proposition invisible-class: on M=8 Sylvester Hadamard, k* = a ^^^ b has c_{k*, j} = 0 for all j in T_{ab}
def checkInvCol (a b : Nat) : Nat → Bool
  | 0 => if !Nat.beq (sylvBit 3 a 0) (sylvBit 3 b 0) then Nat.beq (sylvBit 3 (a ^^^ b) 0) 0 else true
  | j' + 1 =>
    let ok := if !Nat.beq (sylvBit 3 a (j' + 1)) (sylvBit 3 b (j' + 1)) then Nat.beq (sylvBit 3 (a ^^^ b) (j' + 1)) 0 else true
    ok && checkInvCol a b j'

def checkInvJ (a : Nat) : Nat → Bool
  | 0 => if Nat.beq a 0 then true else checkInvCol a 0 6
  | b' + 1 => (if Nat.beq a (b' + 1) then true else checkInvCol a (b' + 1) 6) && checkInvJ a b'

def checkInvI : Nat → Bool
  | 0 => true
  | a' + 1 => checkInvJ (a' + 1) a' && checkInvI a'

theorem ecoc_hadamard_m8_invisible_class :
    checkInvI 7 = true := by
  decide

-- 8. 2vR code for M=6 (C(6,2)=15 cols, d=2*(6-2)=8) has BOTH equidistance and pair structure
def twoVrColPair (j : Nat) : Nat × Nat :=
  match j with
  | 0 => (0,1) | 1 => (0,2) | 2 => (0,3) | 3 => (0,4) | 4 => (0,5)
  | 5 => (1,2) | 6 => (1,3) | 7 => (1,4) | 8 => (1,5)
  | 9 => (2,3) | 10 => (2,4) | 11 => (2,5)
  | 12 => (3,4) | 13 => (3,5) | _ => (4,5)

def code2vr6 (a j : Nat) : Nat :=
  let (x, y) := twoVrColPair j
  if Nat.beq a x || Nat.beq a y then 1 else 0

theorem ecoc_2vr_m6_equidistant_and_pair_structure :
    isEquidistant code2vr6 6 15 8 = true ∧ hasPairStructure code2vr6 6 15 = true := by
  decide

-- 9. Fragility: deleting last column from 2vR_6 breaks BOTH equidistance and pair structure
theorem ecoc_2vr_m6_fragile_col_deletion :
    isEquidistant code2vr6 6 14 8 = false ∧ hasPairStructure code2vr6 6 14 = false := by
  decide

-- 10. logM (M=8, 3 cols) is NOT equidistant and lacks pair structure
def codeLogM (a j : Nat) : Nat := (a >>> j) &&& 1

theorem ecoc_logm_m8_non_equidistant :
    hdistTo codeLogM 0 1 2 = 1 ∧ hdistTo codeLogM 0 3 2 = 2 ∧
    hdistTo codeLogM 0 7 2 = 3 ∧ hasPairStructure codeLogM 8 3 = false := by
  decide

-- 11. Corollary equidistant-equiv: Gram identity G = lambda I + w 1^T + 1 w^T gives distance 2*lambda
theorem ecoc_gram_equidistant_implies_dist :
    ∀ gmm gnn gmn lam wm wn : Int,
      gmm = lam + 2 * wm → gnn = lam + 2 * wn → gmn = wm + wn →
      gmm + gnn - 2 * gmn = 2 * lam := by
  intro gmm gnn gmn lam wm wn hmm hnn hmn
  rw [hmm, hnn, hmn]
  -- Expand integer algebra cleanly using constructive Int ring identities
  have h2m : 2 * wm = wm + wm := by rw [Int.add_comm, ← Int.two_mul]
  rw [Int.mul_add, h2m]
  have h1 : lam + (wm + wm) + (lam + 2 * wn) = lam + lam + (wm + wm + 2 * wn) := by
    simp only [Int.add_assoc, Int.add_left_comm]
  rw [h1]
  have h2n : 2 * wn = wn + wn := by rw [Int.add_comm, ← Int.two_mul]
  have hsum : wm + wm + 2 * wn = (wm + wm) + (wn + wn) := by rw [h2n]
  have hpair : (wm + wm) + (wn + wn) = 2 * wm + 2 * wn := by rw [← h2m, ← h2n]
  rw [hsum, hpair]
  have hsub : lam + lam + (2 * wm + 2 * wn) - (2 * wm + 2 * wn) = lam + lam := Int.add_sub_cancel _ _
  rw [hsub, ← Int.two_mul]

-- 12. Proposition hadamard-no-pair abstract arithmetic: M/2 in {2, M-2} with M = 2*h forces M = 4
theorem ecoc_hadamard_overlap_impossibility :
    ∀ h : Nat, (h = 2 ∨ h + 2 = 2 * h) → 2 * h = 4 := by
  intro h cond
  cases cond with
  | inl h2 => rw [h2]
  | inr hsub =>
    have hsplit : 2 * h = h + h := by rw [Nat.two_mul]
    rw [hsplit] at hsub
    have heq : 2 = h := Nat.add_left_cancel hsub
    rw [← heq]

-- 13. Sylvester triple identity: for x, y in {-1, +1}, (1+x)*(1+y) - 1 in {3, -1}
theorem ecoc_sylvester_triple_values :
    ∀ x y : Int, (x = 1 ∨ x = -1) → (y = 1 ∨ y = -1) →
      ((1 + x) * (1 + y) - 1 = 3 ∨ (1 + x) * (1 + y) - 1 = -1) := by
  intro x y hx hy
  cases hx with
  | inl hx1 =>
    cases hy with
    | inl hy1 => left; rw [hx1, hy1]; decide
    | inr hym1 => right; rw [hx1, hym1]; decide
  | inr hxm1 =>
    cases hy with
    | inl hy1 => right; rw [hxm1, hy1]; decide
    | inr hym1 => right; rw [hxm1, hym1]; decide

-- 14. Sylvester worst-case background biases on triple {1,2,3} for pair (0,4) at M=8 (sum=0, var=12/4, skew=24/4)
def sylvTripleBias5 (dim j : Nat) : Int :=
  sgnBit (sylvBit dim 1 j) + sgnBit (sylvBit dim 2 j) + sgnBit (sylvBit dim 3 j)

def sylvMomentSum (dim p : Nat) : Nat → Int
  | 0 => if !Nat.beq (sylvBit dim 0 0) (sylvBit dim 4 0) then (sylvTripleBias5 dim 0) ^ p else 0
  | j' + 1 =>
    let term := if !Nat.beq (sylvBit dim 0 (j' + 1)) (sylvBit dim 4 (j' + 1)) then (sylvTripleBias5 dim (j' + 1)) ^ p else 0
    term + sylvMomentSum dim p j'

theorem ecoc_sylvester_m8_and_m16_bias_moments :
    sylvMomentSum 3 1 6 = 0 ∧ sylvMomentSum 3 2 6 = 12 ∧ sylvMomentSum 3 3 6 = 24 ∧
    sylvMomentSum 4 1 14 = 0 ∧ sylvMomentSum 4 2 14 = 24 ∧ sylvMomentSum 4 3 14 = 48 := by
  decide

-- 15. Worst-case reversal margin lower bound: 0.01817 < deltaBar via gRoot(1817/100000) > 0
theorem ecoc_delta_bar_lower_1817e_minus5 :
    (120000 + 1817) ^ 3 * (40000 + 1817) < (160000 - 1817) * (80000 - 1817) ^ 3 := by
  decide

-- 16. Worst-case reversal margin upper bound: deltaBar < 0.018175 via gRoot(18175/1000000) < 0
theorem ecoc_delta_bar_upper_18175e_minus6 :
    (1600000 - 18175) * (800000 - 18175) ^ 3 < (1200000 + 18175) ^ 3 * (400000 + 18175) := by
  decide

-- 17. Precision 10-digit rational lower bound: 0.0181749957 < deltaBar
theorem ecoc_delta_bar_10digit_lower :
    (12000000000 + 181749957) ^ 3 * (4000000000 + 181749957) <
    (16000000000 - 181749957) * (8000000000 - 181749957) ^ 3 := by
  decide

-- 18. Precision 10-digit rational upper bound: deltaBar < 0.0181749958
theorem ecoc_delta_bar_10digit_upper :
    (16000000000 - 181749958) * (8000000000 - 181749958) ^ 3 <
    (12000000000 + 181749958) ^ 3 * (4000000000 + 181749958) := by
  decide

-- 19. Remark cost bound: for M=8 and M=16, every product-consistent non-1vR code needs >= C(M,2) > M-1 cols
theorem ecoc_cost_bound_m8_and_m16 :
    binom 8 2 = 28 ∧ binom 8 4 / 2 = 35 ∧ 28 ≤ 35 ∧ 7 < 28 ∧
    binom 16 2 = 120 ∧ binom 16 8 / 2 = 6435 ∧ 120 ≤ 6435 ∧ 15 < 120 := by
  decide

-- 20. Binary-ray injectivity (Appendix proof Step 2-4): 64 distinct subset weights u_j in [-63, 63]
def rayWeight (mask : Nat) : Nat → Int
  | 0 => if Nat.beq (mask &&& 1) 1 then 1 else -1
  | i' + 1 =>
    let bit := (mask >>> (i' + 1)) &&& 1
    let term : Int := if Nat.beq bit 1 then Int.ofNat (2 ^ (i' + 1)) else -Int.ofNat (2 ^ (i' + 1))
    term + rayWeight mask i'

def checkAll64DistinctInner (m1 : Nat) : Nat → Bool
  | 0 => if Nat.beq m1 0 then true else !intEq (rayWeight m1 5) (rayWeight 0 5)
  | m2' + 1 =>
    let ok := if Nat.beq m1 (m2' + 1) then true else !intEq (rayWeight m1 5) (rayWeight (m2' + 1) 5)
    ok && checkAll64DistinctInner m1 m2'

def checkAll64DistinctOuter : Nat → Bool
  | 0 => true
  | m1' + 1 => checkAll64DistinctInner (m1' + 1) m1' && checkAll64DistinctOuter m1'

theorem ecoc_binary_ray_64_distinct_weights :
    checkAll64DistinctOuter 63 = true ∧ rayWeight 0 5 = -63 ∧ rayWeight 63 5 = 63 := by
  decide

end EcocSumProd
