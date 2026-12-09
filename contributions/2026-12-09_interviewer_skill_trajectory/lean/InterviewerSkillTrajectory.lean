/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11035
  Jin et al. — Requirements Interviewer Trajectory Concatenation & Skill Accumulation
  (20 theorems, Init-only).
-/

namespace InterviewerSkillTrajectory

def turnGain (a b : Int) : Int := a + b

def trajPhi (s a1 b1 a2 b2 : Int) : Int := s + turnGain a1 b1 + turnGain a2 b2

theorem turnGain_symm (a b : Int) : turnGain b a = turnGain a b :=
  Int.add_comm b a

theorem turnGain_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= turnGain a b :=
  Int.add_nonneg ha hb

theorem turnGain_pos_left {a b : Int} (ha : 0 < a) (hb : 0 <= b) : 0 < turnGain a b :=
  Int.add_pos_of_pos_of_nonneg ha hb

theorem turnGain_zero (a : Int) : turnGain a 0 = a :=
  Int.add_zero a

theorem trajPhi_split (s a1 b1 a2 b2 : Int) :
    trajPhi s a1 b1 a2 b2 = s + (a1 + a2) + (b1 + b2) := by
  unfold trajPhi turnGain
  rw [Int.add_assoc s (a1 + b1) (a2 + b2)]
  have hm : (a1 + b1) + (a2 + b2) = (a1 + a2) + (b1 + b2) := by
    rw [Int.add_assoc a1 b1 (a2 + b2), Int.add_comm b1 (a2 + b2), Int.add_assoc a2 b2 b1]
    rw [Int.add_comm b2 b1, <- Int.add_assoc a1 a2 (b1 + b2)]
  rw [hm, <- Int.add_assoc s (a1 + a2) (b1 + b2)]

theorem trajPhi_ge_init {s a1 b1 a2 b2 : Int} (h1 : 0 <= turnGain a1 b1) (h2 : 0 <= turnGain a2 b2) :
    s <= trajPhi s a1 b1 a2 b2 := by
  unfold trajPhi
  rw [Int.add_assoc s (turnGain a1 b1) (turnGain a2 b2)]
  have h := Int.add_le_add_left (Int.add_nonneg h1 h2) s
  rw [Int.add_zero] at h
  exact h

theorem trajPhi_step_ge {s a1 b1 a2 b2 : Int} (h2 : 0 <= turnGain a2 b2) :
    s + turnGain a1 b1 <= trajPhi s a1 b1 a2 b2 := by
  unfold trajPhi
  have h := Int.add_le_add_left h2 (s + turnGain a1 b1)
  rw [Int.add_zero] at h
  exact h

theorem trajPhi_zero_turns (s : Int) : trajPhi s 0 0 0 0 = s := by
  unfold trajPhi turnGain
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem trajPhi_shift_s (s c a1 b1 a2 b2 : Int) :
    trajPhi (s + c) a1 b1 a2 b2 = trajPhi s a1 b1 a2 b2 + c := by
  unfold trajPhi
  rw [Int.add_assoc s c (turnGain a1 b1), Int.add_comm c (turnGain a1 b1), <- Int.add_assoc s (turnGain a1 b1) c]
  rw [Int.add_assoc (s + turnGain a1 b1) c (turnGain a2 b2), Int.add_comm c (turnGain a2 b2)]
  rw [<- Int.add_assoc (s + turnGain a1 b1) (turnGain a2 b2) c]

theorem trajPhi_concat (s a1 b1 a2 b2 c1 d1 c2 d2 : Int) :
    trajPhi (trajPhi s a1 b1 a2 b2) c1 d1 c2 d2 =
      s + (turnGain a1 b1 + turnGain a2 b2) + (turnGain c1 d1 + turnGain c2 d2) := by
  unfold trajPhi
  rw [Int.add_assoc s (turnGain a1 b1) (turnGain a2 b2)]
  rw [Int.add_assoc (s + (turnGain a1 b1 + turnGain a2 b2)) (turnGain c1 d1) (turnGain c2 d2)]

theorem trajPhi_mono_s {s1 s2 a1 b1 a2 b2 : Int} (hs : s1 <= s2) :
    trajPhi s1 a1 b1 a2 b2 <= trajPhi s2 a1 b1 a2 b2 := by
  unfold trajPhi
  exact Int.add_le_add_right (Int.add_le_add_right hs _) _

theorem trajPhi_mono_turns {s a1 b1 a2 b2 p1 q1 p2 q2 : Int}
    (h1 : turnGain a1 b1 <= turnGain p1 q1) (h2 : turnGain a2 b2 <= turnGain p2 q2) :
    trajPhi s a1 b1 a2 b2 <= trajPhi s p1 q1 p2 q2 := by
  unfold trajPhi
  exact Int.add_le_add (Int.add_le_add_left h1 s) h2

theorem trajPhi_gain_sub (s a1 b1 a2 b2 : Int) :
    trajPhi s a1 b1 a2 b2 - s = turnGain a1 b1 + turnGain a2 b2 := by
  unfold trajPhi
  rw [Int.add_assoc s (turnGain a1 b1) (turnGain a2 b2), Int.add_comm s _, Int.add_sub_cancel]

theorem trajPhi_scale (k s a1 b1 a2 b2 : Int) :
    trajPhi (k * s) (k * a1) (k * b1) (k * a2) (k * b2) = k * trajPhi s a1 b1 a2 b2 := by
  unfold trajPhi turnGain
  rw [<- Int.mul_add k a1 b1, <- Int.mul_add k a2 b2]
  rw [<- Int.mul_add k s (a1 + b1), <- Int.mul_add k (s + (a1 + b1)) (a2 + b2)]

theorem trajPhi_neg (s a1 b1 a2 b2 : Int) :
    trajPhi (-s) (-a1) (-b1) (-a2) (-b2) = -(trajPhi s a1 b1 a2 b2) := by
  unfold trajPhi turnGain
  rw [<- @Int.neg_add a1 b1, <- @Int.neg_add a2 b2]
  rw [<- @Int.neg_add s (a1 + b1), <- @Int.neg_add (s + (a1 + b1)) (a2 + b2)]

theorem trajPhi_const_turns (s c : Int) : trajPhi s c 0 c 0 = s + 2 * c := by
  unfold trajPhi turnGain
  rw [Int.add_zero, Int.add_assoc s c c, <- Int.two_mul c]

theorem trajPhi_anti_cancel (s a b : Int) : trajPhi s a b (-a) (-b) = s := by
  unfold trajPhi turnGain
  rw [<- @Int.neg_add a b, Int.add_assoc s (a + b) (-(a + b)), Int.add_right_neg, Int.add_zero]

theorem turnGain_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    turnGain a1 b1 <= turnGain a2 b2 :=
  Int.add_le_add ha hb

theorem turnGain_diff (a1 b1 a2 b2 : Int) :
    turnGain a2 b2 - turnGain a1 b1 = (a2 - a1) + (b2 - b1) := by
  unfold turnGain
  rw [@Int.sub_eq_add_neg (a2 + b2) (a1 + b1), @Int.neg_add a1 b1]
  rw [Int.add_assoc a2 b2 (-a1 + -b1), Int.add_comm b2 (-a1 + -b1), Int.add_assoc (-a1) (-b1) b2]
  rw [Int.add_comm (-b1) b2, <- Int.add_assoc a2 (-a1) (b2 + -b1)]
  rw [<- @Int.sub_eq_add_neg a2 a1, <- @Int.sub_eq_add_neg b2 b1]

theorem trajPhi_swap_turns (s a1 b1 a2 b2 : Int) :
    trajPhi s a2 b2 a1 b1 = trajPhi s a1 b1 a2 b2 := by
  unfold trajPhi
  rw [Int.add_assoc s (turnGain a2 b2) (turnGain a1 b1), Int.add_comm (turnGain a2 b2) (turnGain a1 b1)]
  rw [<- Int.add_assoc s (turnGain a1 b1) (turnGain a2 b2)]

end InterviewerSkillTrajectory
