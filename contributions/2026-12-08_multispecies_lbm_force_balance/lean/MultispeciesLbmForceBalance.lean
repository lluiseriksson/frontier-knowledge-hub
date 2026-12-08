/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11266
  Patnaik, Skillen & De Rosis — Multispecies LBM Internal Force Conservation
  (20 theorems, Init-only).
-/

namespace MultispeciesLbmForceBalance

def pairIntForce (k u1 u2 : Int) : Int := k * (u2 - u1)

def speciesTotalForce (fInt fExt : Int) : Int := fInt + fExt

def twoSpeciesNet (f12 f21 e1 e2 : Int) : Int :=
  speciesTotalForce f12 e1 + speciesTotalForce f21 e2

def threeCycleSum (a b c : Int) : Int := (a - b) + (b - c) + (c - a)

theorem pairIntForce_antisymm (k u1 u2 : Int) :
    pairIntForce k u1 u2 + pairIntForce k u2 u1 = 0 := by
  unfold pairIntForce
  rw [<- Int.mul_add k (u2 - u1) (u1 - u2)]
  have hz : (u2 - u1) + (u1 - u2) = 0 := by
    rw [@Int.sub_eq_add_neg u2 u1, @Int.sub_eq_add_neg u1 u2]
    rw [Int.add_assoc u2 (-u1) (u1 + -u2), <- Int.add_assoc (-u1) u1 (-u2)]
    rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  rw [hz, Int.mul_zero]

theorem pairIntForce_neg (k u1 u2 : Int) :
    pairIntForce k u2 u1 = -(pairIntForce k u1 u2) := by
  unfold pairIntForce
  rw [<- Int.mul_neg k (u2 - u1), Int.neg_sub u2 u1]

theorem pairIntForce_equal_vel (k u : Int) : pairIntForce k u u = 0 := by
  unfold pairIntForce
  rw [Int.sub_self, Int.mul_zero]

theorem pairIntForce_zero_coupling (u1 u2 : Int) : pairIntForce 0 u1 u2 = 0 := by
  unfold pairIntForce
  rw [Int.zero_mul]

theorem pairIntForce_shift (k u1 u2 c : Int) :
    pairIntForce k (u1 + c) (u2 + c) = pairIntForce k u1 u2 := by
  unfold pairIntForce
  rw [Int.add_sub_add_right]

theorem twoSpeciesNet_conserved {f12 f21 : Int} (h : f12 + f21 = 0) (e1 e2 : Int) :
    twoSpeciesNet f12 f21 e1 e2 = e1 + e2 := by
  unfold twoSpeciesNet speciesTotalForce
  rw [Int.add_comm f12 e1, Int.add_assoc e1 f12 (f21 + e2)]
  rw [<- Int.add_assoc f12 f21 e2, h, Int.zero_add]

theorem twoSpeciesNet_pair (k u1 u2 e1 e2 : Int) :
    twoSpeciesNet (pairIntForce k u1 u2) (pairIntForce k u2 u1) e1 e2 = e1 + e2 :=
  twoSpeciesNet_conserved (pairIntForce_antisymm k u1 u2) e1 e2

theorem twoSpeciesNet_isolated (k u1 u2 : Int) :
    twoSpeciesNet (pairIntForce k u1 u2) (pairIntForce k u2 u1) 0 0 = 0 :=
  twoSpeciesNet_pair k u1 u2 0 0

theorem twoSpeciesNet_balanced_ext (f12 f21 e : Int) (h : f12 + f21 = 0) :
    twoSpeciesNet f12 f21 e (-e) = 0 := by
  rw [twoSpeciesNet_conserved h e (-e), Int.add_right_neg]

theorem twoSpeciesNet_mono_ext {f12 f21 e1a e1b e2 : Int} (h : e1a <= e1b) :
    twoSpeciesNet f12 f21 e1a e2 <= twoSpeciesNet f12 f21 e1b e2 := by
  unfold twoSpeciesNet speciesTotalForce
  exact Int.add_le_add_right (Int.add_le_add_left h f12) (f21 + e2)

theorem threeCycleSum_zero (a b c : Int) : threeCycleSum a b c = 0 := by
  unfold threeCycleSum
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b c, @Int.sub_eq_add_neg c a]
  rw [Int.add_assoc a (-b) (b + -c), <- Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]
  rw [Int.add_assoc a (-c) (c + -a), <- Int.add_assoc (-c) c (-a), Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem threeCycle_weighted_zero (k a b c : Int) :
    k * (a - b) + k * (b - c) + k * (c - a) = 0 := by
  rw [<- Int.mul_add k (a - b) (b - c), <- Int.mul_add k ((a - b) + (b - c)) (c - a)]
  have hz : (a - b) + (b - c) + (c - a) = 0 := threeCycleSum_zero a b c
  rw [hz, Int.mul_zero]

theorem pairIntForce_sign {k u1 u2 : Int} (hk : 0 <= k) (hu : u1 <= u2) :
    0 <= pairIntForce k u1 u2 :=
  Int.mul_nonneg hk (Int.sub_nonneg_of_le hu)

theorem pairIntForce_rev_nonpos {k u1 u2 : Int} (hk : 0 <= k) (hu : u1 <= u2) :
    pairIntForce k u2 u1 <= 0 := by
  rw [pairIntForce_neg]
  exact Int.neg_nonpos_of_nonneg (pairIntForce_sign hk hu)

theorem pairIntForce_mono_k {k1 k2 u1 u2 : Int} (hk : k1 <= k2) (hu : u1 <= u2) :
    pairIntForce k1 u1 u2 <= pairIntForce k2 u1 u2 :=
  Int.mul_le_mul_of_nonneg_right hk (Int.sub_nonneg_of_le hu)

theorem pairIntForce_add_k (k1 k2 u1 u2 : Int) :
    pairIntForce (k1 + k2) u1 u2 = pairIntForce k1 u1 u2 + pairIntForce k2 u1 u2 :=
  Int.add_mul k1 k2 (u2 - u1)

theorem pairIntForce_scale (m k u1 u2 : Int) :
    pairIntForce (m * k) u1 u2 = m * pairIntForce k u1 u2 :=
  Int.mul_assoc m k (u2 - u1)

theorem pairIntForce_sample : pairIntForce 5 (-1) 3 = 20 := rfl

theorem twoSpeciesNet_sample : twoSpeciesNet 20 (-20) 7 (-3) = 4 := rfl

theorem threeCycleSum_sample : threeCycleSum 10 4 7 = 0 := rfl

end MultispeciesLbmForceBalance
