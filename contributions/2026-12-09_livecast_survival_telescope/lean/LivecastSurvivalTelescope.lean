/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11107
  Zhu et al. — LiveCast Discrete Hazard-Survival Telescoping & Mixture Laws
  (20 theorems, Init-only).
-/

namespace LivecastSurvivalTelescope

def pmfStep (s h : Int) : Int := s * h

def survStep (s h d : Int) : Int := s * (d - h)

def mix2 (w1 w2 x1 x2 : Int) : Int := w1 * x1 + w2 * x2

theorem step_conservation (s h d : Int) : pmfStep s h + survStep s h d = s * d := by
  unfold pmfStep survStep
  rw [<- Int.mul_add s h (d - h), @Int.sub_eq_add_neg d h, Int.add_comm d (-h)]
  rw [<- Int.add_assoc h (-h) d, Int.add_right_neg, Int.zero_add]

theorem pmfStep_eq_sub (s h d : Int) : pmfStep s h = s * d - survStep s h d := by
  rw [<- step_conservation s h d, Int.add_sub_cancel]

theorem survStep_eq_sub (s h d : Int) : survStep s h d = s * d - pmfStep s h := by
  rw [<- step_conservation s h d, Int.add_comm (pmfStep s h) (survStep s h d), Int.add_sub_cancel]

theorem pmfStep_zero_h (s : Int) : pmfStep s 0 = 0 := by
  unfold pmfStep
  exact Int.mul_zero s

theorem survStep_zero_h (s d : Int) : survStep s 0 d = s * d := by
  unfold survStep
  rw [Int.sub_zero]

theorem pmfStep_full_h (s d : Int) : pmfStep s d = s * d := rfl

theorem survStep_full_h (s d : Int) : survStep s d d = 0 := by
  unfold survStep
  rw [Int.sub_self, Int.mul_zero]

theorem pmfStep_nonneg {s h : Int} (hs : 0 <= s) (hh : 0 <= h) : 0 <= pmfStep s h :=
  Int.mul_nonneg hs hh

theorem survStep_nonneg {s h d : Int} (hs : 0 <= s) (hd : h <= d) : 0 <= survStep s h d :=
  Int.mul_nonneg hs (Int.sub_nonneg_of_le hd)

theorem pmfStep_le_total {s h d : Int} (hs : 0 <= s) (hd : h <= d) : pmfStep s h <= s * d := by
  rw [pmfStep_eq_sub s h d]
  have h1 := Int.sub_le_sub_left (survStep_nonneg hs hd) (s * d)
  rw [Int.sub_zero] at h1
  exact h1

theorem survStep_le_total {s h d : Int} (hs : 0 <= s) (hh : 0 <= h) : survStep s h d <= s * d := by
  rw [survStep_eq_sub s h d]
  have h1 := Int.sub_le_sub_left (pmfStep_nonneg hs hh) (s * d)
  rw [Int.sub_zero] at h1
  exact h1

theorem twoStep_conservation (s0 h1 h2 d : Int) :
    pmfStep s0 h1 * d + pmfStep (survStep s0 h1 d) h2 + survStep (survStep s0 h1 d) h2 d = s0 * d * d := by
  rw [Int.add_assoc, step_conservation (survStep s0 h1 d) h2 d]
  rw [<- Int.add_mul (pmfStep s0 h1) (survStep s0 h1 d) d, step_conservation s0 h1 d]

theorem threeStep_conservation (s0 h1 h2 h3 d : Int) :
    pmfStep s0 h1 * (d * d) + pmfStep (survStep s0 h1 d) h2 * d +
      pmfStep (survStep (survStep s0 h1 d) h2 d) h3 +
      survStep (survStep (survStep s0 h1 d) h2 d) h3 d = s0 * d * (d * d) := by
  rw [Int.add_assoc (pmfStep s0 h1 * (d * d) + pmfStep (survStep s0 h1 d) h2 * d)]
  rw [step_conservation (survStep (survStep s0 h1 d) h2 d) h3 d]
  rw [Int.add_assoc (pmfStep s0 h1 * (d * d)) (pmfStep (survStep s0 h1 d) h2 * d)]
  rw [<- Int.add_mul (pmfStep (survStep s0 h1 d) h2) (survStep (survStep s0 h1 d) h2 d) d]
  rw [step_conservation (survStep s0 h1 d) h2 d]
  rw [Int.mul_assoc (survStep s0 h1 d) d d, <- Int.add_mul (pmfStep s0 h1) (survStep s0 h1 d) (d * d)]
  rw [step_conservation s0 h1 d]

theorem survStep_mono_s {s1 s2 h d : Int} (hs : s1 <= s2) (hd : h <= d) :
    survStep s1 h d <= survStep s2 h d :=
  Int.mul_le_mul_of_nonneg_right hs (Int.sub_nonneg_of_le hd)

theorem survStep_anti_h {s h1 h2 d : Int} (hs : 0 <= s) (hh : h1 <= h2) :
    survStep s h2 d <= survStep s h1 d :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hh d) hs

theorem pmfStep_mono_h {s h1 h2 : Int} (hs : 0 <= s) (hh : h1 <= h2) :
    pmfStep s h1 <= pmfStep s h2 :=
  Int.mul_le_mul_of_nonneg_left hh hs

theorem mix2_const (w1 w2 c d : Int) (hw : w1 + w2 = d) : mix2 w1 w2 c c = d * c := by
  unfold mix2
  rw [<- Int.add_mul w1 w2 c, hw]

theorem mix2_add (w1 w2 a1 b1 a2 b2 : Int) :
    mix2 w1 w2 (a1 + b1) (a2 + b2) = mix2 w1 w2 a1 a2 + mix2 w1 w2 b1 b2 := by
  unfold mix2
  rw [Int.mul_add w1 a1 b1, Int.mul_add w2 a2 b2]
  rw [Int.add_assoc (w1 * a1) (w1 * b1) (w2 * a2 + w2 * b2), Int.add_comm (w1 * b1) (w2 * a2 + w2 * b2)]
  rw [Int.add_assoc (w2 * a2) (w2 * b2) (w1 * b1), Int.add_comm (w2 * b2) (w1 * b1)]
  rw [<- Int.add_assoc (w1 * a1) (w2 * a2) (w1 * b1 + w2 * b2)]

theorem mix2_step_conservation (w1 w2 s1 h1 s2 h2 d : Int) :
    mix2 w1 w2 (pmfStep s1 h1) (pmfStep s2 h2) + mix2 w1 w2 (survStep s1 h1 d) (survStep s2 h2 d) =
      mix2 w1 w2 s1 s2 * d := by
  rw [<- mix2_add, step_conservation s1 h1 d, step_conservation s2 h2 d]
  unfold mix2
  rw [<- Int.mul_assoc w1 s1 d, <- Int.mul_assoc w2 s2 d, Int.add_mul (w1 * s1) (w2 * s2) d]

theorem mix2_bounds {w1 w2 x1 x2 lo hi : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (hx1 : lo <= x1) (hx2 : lo <= x2) (hy1 : x1 <= hi) (hy2 : x2 <= hi) :
    (w1 + w2) * lo <= mix2 w1 w2 x1 x2 /\ mix2 w1 w2 x1 x2 <= (w1 + w2) * hi := by
  unfold mix2
  rw [Int.add_mul w1 w2 lo, Int.add_mul w1 w2 hi]
  exact And.intro
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx1 hw1) (Int.mul_le_mul_of_nonneg_left hx2 hw2))
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hy1 hw1) (Int.mul_le_mul_of_nonneg_left hy2 hw2))

end LivecastSurvivalTelescope
