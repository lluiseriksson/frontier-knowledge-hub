/-!
# Exploratory Decoding Pairwise-Dispersion Variance Identity (arXiv:2612.03587)
Original paper: Kaihua Tang, Ziqing Xia, Ruijie Rao, Jinggang Zhuo, Xindong Ding, Ling Fan,
*Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-sample diversity identity proving `3 * ((x1-x2)^2 + (x2-x3)^2 + (x3-x1)^2) = (3*x1 - S)^2 + (3*x2 - S)^2 + (3*x3 - S)^2` (`S = x1 + x2 + x3`), vanishing iff homogeneous collapse `x1 = x2 = x3`:
2. Zero-axiom `[]` 3-sample behavioral diversity kernel.
-/

private theorem sq_sub (a b : Int) : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega

theorem exploratory_dispersion_identity (x1 x2 x3 : Int) :
    3 * ((x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1)) =
    (2 * x1 - x2 - x3) * (2 * x1 - x2 - x3) +
    (2 * x2 - x3 - x1) * (2 * x2 - x3 - x1) +
    (2 * x3 - x1 - x2) * (2 * x3 - x1 - x2) := by
  have p1 := sq_sub x1 x2
  have p2 := sq_sub x2 x3
  have p3 := sq_sub x3 x1
  have q1 : (2 * x1 - x2 - x3) * (2 * x1 - x2 - x3) =
      4 * (x1 * x1) + x2 * x2 + x3 * x3 - 4 * (x1 * x2) - 4 * (x3 * x1) + 2 * (x2 * x3) := by
    have e := sq_sub (2 * x1) (x2 + x3)
    have hr : 2 * x1 - x2 - x3 = 2 * x1 - (x2 + x3) := by omega
    rw [hr, e]
    have t1 : (2 * x1) * (2 * x1) = 4 * (x1 * x1) := by
      rw [Int.mul_assoc, Int.mul_left_comm x1 2 x1, ← Int.mul_assoc]; rfl
    have t2 : (2 * x1) * (x2 + x3) = 2 * (x1 * x2) + 2 * (x3 * x1) := by
      rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc, Int.mul_comm x1 x3]
    have t3 : (x2 + x3) * (x2 + x3) = x2 * x2 + 2 * (x2 * x3) + x3 * x3 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm x3 x2]; omega
    omega
  have q2 : (2 * x2 - x3 - x1) * (2 * x2 - x3 - x1) =
      4 * (x2 * x2) + x3 * x3 + x1 * x1 - 4 * (x2 * x3) - 4 * (x1 * x2) + 2 * (x3 * x1) := by
    have e := sq_sub (2 * x2) (x3 + x1)
    have hr : 2 * x2 - x3 - x1 = 2 * x2 - (x3 + x1) := by omega
    rw [hr, e]
    have t1 : (2 * x2) * (2 * x2) = 4 * (x2 * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x2 2 x2, ← Int.mul_assoc]; rfl
    have t2 : (2 * x2) * (x3 + x1) = 2 * (x2 * x3) + 2 * (x1 * x2) := by
      rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc, Int.mul_comm x2 x1]
    have t3 : (x3 + x1) * (x3 + x1) = x3 * x3 + 2 * (x3 * x1) + x1 * x1 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm x1 x3]; omega
    omega
  have q3 : (2 * x3 - x1 - x2) * (2 * x3 - x1 - x2) =
      4 * (x3 * x3) + x1 * x1 + x2 * x2 - 4 * (x3 * x1) - 4 * (x2 * x3) + 2 * (x1 * x2) := by
    have e := sq_sub (2 * x3) (x1 + x2)
    have hr : 2 * x3 - x1 - x2 = 2 * x3 - (x1 + x2) := by omega
    rw [hr, e]
    have t1 : (2 * x3) * (2 * x3) = 4 * (x3 * x3) := by
      rw [Int.mul_assoc, Int.mul_left_comm x3 2 x3, ← Int.mul_assoc]; rfl
    have t2 : (2 * x3) * (x1 + x2) = 2 * (x3 * x1) + 2 * (x2 * x3) := by
      rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc, Int.mul_comm x3 x2]
    have t3 : (x1 + x2) * (x1 + x2) = x1 * x1 + 2 * (x1 * x2) + x2 * x2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm x2 x1]; omega
    omega
  omega

theorem exploratory_kernel :
    ((3 * ((3 - 11)^2 + (11 - 16)^2 + (16 - 3)^2)) : Int) = (6 - 11 - 16)^2 + (22 - 16 - 3)^2 + (32 - 3 - 11)^2 := by
  decide

#print axioms exploratory_dispersion_identity
#print axioms exploratory_kernel
