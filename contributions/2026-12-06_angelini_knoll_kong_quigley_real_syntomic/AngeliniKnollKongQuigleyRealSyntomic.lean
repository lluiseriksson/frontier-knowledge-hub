/-
  AngeliniKnollKongQuigleyRealSyntomic.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core RO(C_2) and
  Artin-Tate R-motivic grading identities for arXiv:2505.24734:
  "Real syntomic cohomology"
  by Gabriel Angelini-Knoll, Hana Jia Kong, and J. D. Quigley.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace AngeliniKnollKongQuigleyRealSyntomic

/-- Virtual RO(C_2)-representation degree a + b*sigma. -/
structure ROC2 where
  a : Int
  b : Int

/-- R-motivic bigraded sphere S^{top, weight}. -/
structure MotDeg where
  top : Int
  w : Int

def roAdd (x y : ROC2) : ROC2 := ⟨x.a + y.a, x.b + y.b⟩
def roSub (x y : ROC2) : ROC2 := ⟨x.a - y.a, x.b - y.b⟩
def roScale (k : Int) (x : ROC2) : ROC2 := ⟨k * x.a, k * x.b⟩

/-- Trivial rep 1 and sign rep sigma; regular representation rho = 1 + sigma. -/
def rep1 : ROC2 := ⟨1, 0⟩
def repSigma : ROC2 := ⟨0, 1⟩
def repRho : ROC2 := roAdd rep1 repSigma

/-- Artin-Tate R-motivic realization functor nu_R grading: a + b*sigma -> (a + b, b). -/
def nuR (x : ROC2) : MotDeg := ⟨x.a + x.b, x.b⟩

/-- Slice parity / strongly-even gap offset: b - a (gap when in {1, 2, 3}). -/
def gapOffset (x : ROC2) : Int := x.b - x.a

/-- Real syntomic Adams-type spectral sequence differential on (s, t, w). -/
def ssTargetStem (r s t : Int) : Int := (t + r - 1) - (s + r)
def ssOrigStem (s t : Int) : Int := t - s

theorem repRho_explicit : repRho = ⟨1, 1⟩ := rfl
theorem repRho_nuR_P1 : nuR repRho = ⟨2, 1⟩ := rfl
theorem repGm_nuR : nuR (roSub repSigma rep1) = ⟨0, 1⟩ := rfl
theorem koR_bott_nuR : nuR (roScale 4 repRho) = ⟨8, 4⟩ := rfl

theorem roAdd_comm (x y : ROC2) : roAdd x y = roAdd y x := by
  dsimp only [roAdd]
  rw [Int.add_comm x.a y.a, Int.add_comm x.b y.b]

theorem roAdd_assoc (x y z : ROC2) : roAdd (roAdd x y) z = roAdd x (roAdd y z) := by
  dsimp only [roAdd]
  rw [Int.add_assoc x.a y.a z.a, Int.add_assoc x.b y.b z.b]

theorem nuR_additive (x y : ROC2) :
    nuR (roAdd x y) = ⟨(nuR x).top + (nuR y).top, (nuR x).w + (nuR y).w⟩ := by
  dsimp only [nuR, roAdd]
  simp only [Int.add_assoc]
  rw [← Int.add_assoc y.a x.b y.b, Int.add_comm y.a x.b, Int.add_assoc x.b y.a y.b]

theorem nuR_scale_rho (k : Int) : nuR (roScale k repRho) = ⟨k + k, k⟩ := by
  dsimp only [nuR, roScale]
  rw [repRho_explicit]
  simp only [Int.mul_one]

theorem gapOffset_rho_zero (k : Int) : gapOffset (roScale k repRho) = 0 := by
  dsimp only [gapOffset, roScale]
  rw [repRho_explicit]
  simp only [Int.mul_one]
  exact Int.sub_self k

theorem gapOffset_shift_neg (k i : Int) :
    gapOffset (roSub (roScale k repRho) ⟨i, 0⟩) = i := by
  dsimp only [gapOffset, roSub, roScale]
  rw [repRho_explicit]
  simp only [Int.mul_one, Int.sub_zero]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc k (-k) i, Int.add_right_neg, Int.zero_add]

theorem gapOffset_i1 (k : Int) : gapOffset (roSub (roScale k repRho) ⟨1, 0⟩) = 1 :=
  gapOffset_shift_neg k 1

theorem gapOffset_i2 (k : Int) : gapOffset (roSub (roScale k repRho) ⟨2, 0⟩) = 2 :=
  gapOffset_shift_neg k 2

theorem gapOffset_i3 (k : Int) : gapOffset (roSub (roScale k repRho) ⟨3, 0⟩) = 3 :=
  gapOffset_shift_neg k 3

theorem ss_differential_stem_shift (r s t : Int) :
    ssTargetStem r s t = ssOrigStem s t - 1 := by
  dsimp only [ssTargetStem, ssOrigStem]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
  have lcomm : ∀ p q w : Int, p + (q + w) = q + (p + w) := fun p q w => by
    rw [← Int.add_assoc, Int.add_comm p q, Int.add_assoc]
  rw [lcomm (-1) (-s) (-r), Int.add_comm (-1) (-r)]
  rw [lcomm r (-s) (-r + -1), ← Int.add_assoc r (-r) (-1), Int.add_right_neg, Int.zero_add]

theorem bpR_v1_nuR : nuR (roScale 1 repRho) = ⟨2, 1⟩ := rfl
theorem bpR_v2_nuR : nuR (roScale 3 repRho) = ⟨6, 3⟩ := rfl
theorem bpR_v3_nuR : nuR (roScale 7 repRho) = ⟨14, 7⟩ := rfl

theorem underlying_minus_weight_equals_fixed (x : ROC2) :
    (nuR x).top - (nuR x).w = x.a := by
  dsimp only [nuR]
  exact Int.add_sub_cancel x.a x.b

theorem roScale_zero (x : ROC2) : roScale 0 x = ⟨0, 0⟩ := by
  dsimp only [roScale]
  simp only [Int.zero_mul]

theorem roAdd_zero_right (x : ROC2) : roAdd x ⟨0, 0⟩ = x := by
  cases x
  dsimp only [roAdd]
  simp only [Int.add_zero]

end AngeliniKnollKongQuigleyRealSyntomic
