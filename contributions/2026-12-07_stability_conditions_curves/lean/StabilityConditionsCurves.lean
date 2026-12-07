namespace StabilityConditionsCurves

/-- Exact rational slope `deg / rk` (`rk >= 1`), ordered by cross-multiplication `d1 * r2 <= d2 * r1`. -/
structure Slope where
  deg : Int
  rk : Nat

def slopeLe (s1 s2 : Slope) : Bool :=
  decide (s1.deg * Int.ofNat s2.rk <= s2.deg * Int.ofNat s1.rk)

def slopeLt (s1 s2 : Slope) : Bool :=
  decide (s1.deg * Int.ofNat s2.rk < s2.deg * Int.ofNat s1.rk)

/-- Shifting by line bundle `L^n` (`deg L = dL`) changes `deg E` by `n * rk E * dL`. -/
def twistNeg (s : Slope) (n dL : Nat) : Slope :=
  ⟨s.deg - Int.ofNat (n * s.rk * dL), s.rk⟩

/-- Integer phase bounds `(phi_minus, phi_plus)` for Harder-Narasimhan intervals. -/
structure HNRange where
  pmin : Int
  pmax : Int

/-- Shift functor `[1]` translates phases by `+1` (`P(phi + 1) = P(phi)[1]`). -/
def shiftRange (r : HNRange) (k : Int) : HNRange :=
  ⟨r.pmin + k, r.pmax + k⟩

/-- Extension envelope for a distinguished triangle `A -> E -> B` (`lemma:P(I)_extension_closed`). -/
def extUpper (a b : Int) : Int :=
  if a <= b then b else a

def extLower (a b : Int) : Int :=
  if a <= b then a else b

/-- Discrete Hom vanishing predicate (`lem:zero_phase`): `phi^-(E) > phi^+(E') => Hom = 0`. -/
def homZeroByPhase (eMinus ePrimePlus : Int) : Bool :=
  decide (ePrimePlus < eMinus)

/-- Chunyi Li weak vs strict comparison on integer phase tables (`defn:relation`). -/
def liWeak (phiOmegaPlus phiSigma : Int) : Bool :=
  decide (phiOmegaPlus <= phiSigma)

def liStrict (phiOmegaPlus phiSigma : Int) : Bool :=
  decide (phiOmegaPlus < phiSigma)

theorem shiftRange_zero (r : HNRange) : shiftRange r 0 = r := by
  cases r with
  | mk lo hi =>
      change HNRange.mk (lo + 0) (hi + 0) = HNRange.mk lo hi
      rw [Int.add_zero, Int.add_zero]

theorem shiftRange_add (r : HNRange) (a b : Int) :
    shiftRange (shiftRange r a) b = shiftRange r (a + b) := by
  change HNRange.mk ((r.pmin + a) + b) ((r.pmax + a) + b) =
    HNRange.mk (r.pmin + (a + b)) (r.pmax + (a + b))
  rw [Int.add_assoc, Int.add_assoc]

theorem shiftRange_width (r : HNRange) (k : Int) :
    (shiftRange r k).pmax - (shiftRange r k).pmin = r.pmax - r.pmin := by
  change (r.pmax + k) - (r.pmin + k) = r.pmax - r.pmin
  rw [Int.add_sub_add_right]

theorem extUpper_ge_left (a b : Int) : a <= extUpper a b := by
  change a <= (if a <= b then b else a)
  cases Int.decLe a b with
  | isTrue hab => exact hab
  | isFalse _ => exact Int.le_refl a

theorem extUpper_ge_right (a b : Int) : b <= extUpper a b := by
  change b <= (if a <= b then b else a)
  cases Int.decLe a b with
  | isTrue _ => exact Int.le_refl b
  | isFalse hna =>
      cases Int.le_total a b with
      | inl hab => exact absurd hab hna
      | inr hba => exact hba

theorem extUpper_le_bound (a b hi : Int) (ha : a <= hi) (hb : b <= hi) :
    extUpper a b <= hi := by
  change (if a <= b then b else a) <= hi
  cases Int.decLe a b with
  | isTrue _ => exact hb
  | isFalse _ => exact ha

theorem extUpper_symm (a b : Int) : extUpper a b = extUpper b a :=
  Int.le_antisymm
    (extUpper_le_bound a b (extUpper b a) (extUpper_ge_right b a) (extUpper_ge_left b a))
    (extUpper_le_bound b a (extUpper a b) (extUpper_ge_right a b) (extUpper_ge_left a b))

theorem extLower_le_left (a b : Int) : extLower a b <= a := by
  change (if a <= b then a else b) <= a
  cases Int.decLe a b with
  | isTrue _ => exact Int.le_refl a
  | isFalse hna =>
      cases Int.le_total a b with
      | inl hab => exact absurd hab hna
      | inr hba => exact hba

theorem extLower_le_right (a b : Int) : extLower a b <= b := by
  change (if a <= b then a else b) <= b
  cases Int.decLe a b with
  | isTrue hab => exact hab
  | isFalse _ => exact Int.le_refl b

theorem extLower_ge_bound (a b lo : Int) (ha : lo <= a) (hb : lo <= b) :
    lo <= extLower a b := by
  change lo <= (if a <= b then a else b)
  cases Int.decLe a b with
  | isTrue _ => exact ha
  | isFalse _ => exact hb

theorem liStrict_implies_weak (x y : Int) (h : liStrict x y = true) :
    liWeak x y = true := by
  change decide (x < y) = true at h
  change decide (x <= y) = true
  exact decide_eq_true (Int.le_of_lt (of_decide_eq_true h))

theorem liWeak_refl (x : Int) : liWeak x x = true := by
  change decide (x <= x) = true
  exact decide_eq_true (Int.le_refl x)

theorem liWeak_trans (x y z : Int) (h1 : liWeak x y = true) (h2 : liWeak y z = true) :
    liWeak x z = true := by
  change decide (x <= y) = true at h1
  change decide (y <= z) = true at h2
  change decide (x <= z) = true
  exact decide_eq_true (Int.le_trans (of_decide_eq_true h1) (of_decide_eq_true h2))

theorem liStrict_trans (x y z : Int) (h1 : liStrict x y = true) (h2 : liStrict y z = true) :
    liStrict x z = true := by
  change decide (x < y) = true at h1
  change decide (y < z) = true at h2
  change decide (x < z) = true
  exact decide_eq_true (Int.lt_trans (of_decide_eq_true h1) (of_decide_eq_true h2))

theorem okada_boundary_separates :
    liWeak 1 1 = true /\ liStrict 1 1 = false := by
  decide

theorem homZero_witness_strict : homZeroByPhase 3 2 = true := by decide

theorem homZero_witness_shift (a b : Int) (h : homZeroByPhase a b = true) :
    homZeroByPhase (a + 1) (b + 1) = true := by
  change decide (b < a) = true at h
  change decide (b + 1 < a + 1) = true
  exact decide_eq_true (Int.add_lt_add_right (of_decide_eq_true h) 1)

theorem twistNeg_zero (s : Slope) (dL : Nat) : twistNeg s 0 dL = s := by
  cases s with
  | mk deg rk =>
      change Slope.mk (deg - Int.ofNat (0 * rk * dL)) rk = Slope.mk deg rk
      rw [Nat.zero_mul, Nat.zero_mul]
      change Slope.mk (deg - 0) rk = Slope.mk deg rk
      rw [Int.sub_zero]

theorem slope_sample_twist :
    slopeLt (twistNeg ⟨1, 2⟩ 1 2) ⟨1, 2⟩ = true := by decide

theorem liStrict_irrefl (x : Int) : liStrict x x = false := by
  change decide (x < x) = false
  exact decide_eq_false (Int.lt_irrefl x)

end StabilityConditionsCurves
