/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11625
  Asiaee, Ma & Sarkar — Causal Roles of Cell State and Abundance
  (20 theorems, Init-only).
-/

namespace SpatialOmicsRingAbundanceCausality

def ringBuffer (rOut rBuf : Nat) : Nat := 2 * rOut + rBuf

def ringSum2 (z1 z2 : Int) : Int := z1 + z2

def tauLinear (alpha delta : Int) : Int := alpha * delta

theorem ringBuffer_ge_two_rout (rOut rBuf : Nat) :
    2 * rOut <= ringBuffer rOut rBuf :=
  Nat.le_add_right (2 * rOut) rBuf

theorem ringBuffer_ge_rbuf (rOut rBuf : Nat) :
    rBuf <= ringBuffer rOut rBuf :=
  Nat.le_add_left rBuf (2 * rOut)

theorem ringBuffer_zero_buf (rOut : Nat) : ringBuffer rOut 0 = 2 * rOut :=
  Nat.add_zero (2 * rOut)

theorem ringBuffer_mono_out {r1 r2 buf : Nat} (h : r1 <= r2) :
    ringBuffer r1 buf <= ringBuffer r2 buf :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) buf

theorem ringBuffer_mono_buf {r b1 b2 : Nat} (h : b1 <= b2) :
    ringBuffer r b1 <= ringBuffer r b2 :=
  Nat.add_le_add_left h (2 * r)

theorem ringSum2_comm (z1 z2 : Int) : ringSum2 z1 z2 = ringSum2 z2 z1 :=
  Int.add_comm z1 z2

theorem ringSum2_diag (z : Int) : ringSum2 z z = 2 * z :=
  (Int.two_mul z).symm

theorem ringSum2_lower {z1 z2 lo : Int} (h1 : lo <= z1) (h2 : lo <= z2) :
    2 * lo <= ringSum2 z1 z2 := by
  unfold ringSum2
  rw [Int.two_mul lo]
  exact Int.add_le_add h1 h2

theorem ringSum2_upper {z1 z2 hi : Int} (h1 : z1 <= hi) (h2 : z2 <= hi) :
    ringSum2 z1 z2 <= 2 * hi := by
  unfold ringSum2
  rw [Int.two_mul hi]
  exact Int.add_le_add h1 h2

theorem ringSum2_shift (z1 z2 delta : Int) :
    ringSum2 (z1 + delta) (z2 + delta) = ringSum2 z1 z2 + 2 * delta := by
  unfold ringSum2
  rw [Int.add_assoc z1 delta (z2 + delta), Int.add_comm delta (z2 + delta)]
  rw [Int.add_assoc z2 delta delta, <- Int.add_assoc z1 z2 (delta + delta)]
  rw [<- Int.two_mul delta]

theorem tauLinear_zero_delta (alpha : Int) : tauLinear alpha 0 = 0 :=
  Int.mul_zero alpha

theorem tauLinear_zero_alpha (delta : Int) : tauLinear 0 delta = 0 :=
  Int.zero_mul delta

theorem tauLinear_neg_delta (alpha delta : Int) :
    tauLinear alpha (-delta) = -(tauLinear alpha delta) :=
  Int.mul_neg alpha delta

theorem tauLinear_add (alpha d1 d2 : Int) :
    tauLinear alpha (d1 + d2) = tauLinear alpha d1 + tauLinear alpha d2 :=
  Int.mul_add alpha d1 d2

theorem tauLinear_mono {alpha d1 d2 : Int} (ha : 0 <= alpha) (hd : d1 <= d2) :
    tauLinear alpha d1 <= tauLinear alpha d2 :=
  Int.mul_le_mul_of_nonneg_left hd ha

theorem tauLinear_nonneg {alpha delta : Int} (ha : 0 <= alpha) (hd : 0 <= delta) :
    0 <= tauLinear alpha delta :=
  Int.mul_nonneg ha hd

theorem ring_contact_branch_zero (nContact : Nat) (h : nContact = 0) :
    nContact * 1 = 0 := by
  rw [h, Nat.zero_mul]

theorem ringBuffer_sample : ringBuffer 50 25 = 125 := rfl

theorem ringSum2_sample : ringSum2 3 7 = 10 := rfl

theorem tauLinear_sample : tauLinear 4 5 = 20 := rfl

end SpatialOmicsRingAbundanceCausality
