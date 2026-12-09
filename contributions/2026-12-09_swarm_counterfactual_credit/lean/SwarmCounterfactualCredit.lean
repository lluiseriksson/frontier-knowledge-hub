/-
  arXiv:2612.10834 — Swarm Counterfactual LOO Advantage & Baseline Equivalence
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SwarmCounterfactualCredit

def looAdv (n rSelf rSum : Int) : Int := (n - 1) * rSelf - (rSum - rSelf)

def centeredAdv (n rSelf rSum : Int) : Int := n * rSelf - rSum

def rawEnergy2 (r1 r2 : Int) : Int := r1 * r1 + r2 * r2

def baseShift2 (r1 r2 b : Int) : Int := (r1 - b) * (r1 - b) + (r2 - b) * (r2 - b)

theorem sw_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem looAdv_eq_centered (n rSelf rSum : Int) :
    looAdv n rSelf rSum = centeredAdv n rSelf rSum := by
  unfold looAdv centeredAdv
  rw [Int.sub_mul n 1 rSelf, Int.one_mul]
  rw [@Int.sub_eq_add_neg (n * rSelf) rSelf, @Int.sub_eq_add_neg rSum rSelf]
  rw [@Int.sub_eq_add_neg (n * rSelf + -rSelf) (rSum + -rSelf), @Int.neg_add rSum (-rSelf), Int.neg_neg]
  rw [Int.add_assoc (n * rSelf) (-rSelf) (-rSum + rSelf), Int.add_comm (-rSelf) (-rSum + rSelf)]
  rw [Int.add_assoc (-rSum) rSelf (-rSelf), Int.add_right_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg (n * rSelf) rSum]

theorem looAdv_equal_rewards (n r : Int) : looAdv n r (n * r) = 0 := by
  rw [looAdv_eq_centered]
  unfold centeredAdv
  exact Int.sub_self (n * r)

theorem looAdv_two_agents (r1 r2 : Int) : looAdv 2 r1 (r1 + r2) = r1 - r2 := by
  rw [looAdv_eq_centered]
  unfold centeredAdv
  rw [Int.two_mul r1, @Int.sub_eq_add_neg (r1 + r1) (r1 + r2), @Int.neg_add r1 r2]
  rw [Int.add_assoc r1 r1 (-r1 + -r2), <- Int.add_assoc r1 (-r1) (-r2), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg r1 r2]

theorem looAdv_two_zero_sum (r1 r2 : Int) :
    looAdv 2 r1 (r1 + r2) + looAdv 2 r2 (r1 + r2) = 0 := by
  rw [looAdv_two_agents r1 r2, Int.add_comm r1 r2, looAdv_two_agents r2 r1]
  rw [@Int.sub_eq_add_neg r1 r2, @Int.sub_eq_add_neg r2 r1]
  rw [Int.add_assoc r1 (-r2) (r2 + -r1), <- Int.add_assoc (-r2) r2 (-r1), Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem centeredAdv_mono_self {n r1 r2 rSum : Int} (hn : 0 <= n) (hr : r1 <= r2) :
    centeredAdv n r1 rSum <= centeredAdv n r2 rSum :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hr hn) rSum

theorem centeredAdv_anti_sum {n rSelf s1 s2 : Int} (hs : s1 <= s2) :
    centeredAdv n rSelf s2 <= centeredAdv n rSelf s1 := by
  unfold centeredAdv
  rw [@Int.sub_eq_add_neg (n * rSelf) s2, @Int.sub_eq_add_neg (n * rSelf) s1]
  exact Int.add_le_add_left (Int.neg_le_neg hs) (n * rSelf)

theorem centeredAdv_shift_invariant (n rSelf c : Int) (rSum : Int) :
    centeredAdv n (rSelf + c) (rSum + n * c) = centeredAdv n rSelf rSum := by
  unfold centeredAdv
  rw [Int.mul_add n rSelf c]
  rw [@Int.sub_eq_add_neg (n * rSelf + n * c) (rSum + n * c), @Int.neg_add rSum (n * c)]
  rw [Int.add_assoc (n * rSelf) (n * c) (-rSum + -(n * c)), Int.add_comm (-rSum) (-(n * c))]
  rw [<- Int.add_assoc (n * c) (-(n * c)) (-rSum), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (n * rSelf) rSum]

theorem centeredAdv_scale (k n rSelf rSum : Int) :
    centeredAdv n (k * rSelf) (k * rSum) = k * centeredAdv n rSelf rSum := by
  unfold centeredAdv
  rw [<- Int.mul_assoc n k rSelf, Int.mul_comm n k, Int.mul_assoc k n rSelf, <- Int.mul_sub k (n * rSelf) rSum]

theorem rawEnergy2_nonneg (r1 r2 : Int) : 0 <= rawEnergy2 r1 r2 :=
  Int.add_nonneg (sw_sq_nonneg r1) (sw_sq_nonneg r2)

theorem baseShift2_nonneg (r1 r2 b : Int) : 0 <= baseShift2 r1 r2 b :=
  Int.add_nonneg (sw_sq_nonneg (r1 - b)) (sw_sq_nonneg (r2 - b))

theorem baseShift2_zero (r1 r2 : Int) : baseShift2 r1 r2 0 = rawEnergy2 r1 r2 := by
  unfold baseShift2 rawEnergy2
  rw [Int.sub_zero, Int.sub_zero]

theorem baseShift2_equal (r : Int) : baseShift2 r r r = 0 := by
  unfold baseShift2
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem baseShift2_symm (r1 r2 b : Int) : baseShift2 r1 r2 b = baseShift2 r2 r1 b := by
  unfold baseShift2
  rw [Int.add_comm ((r1 - b) * (r1 - b)) ((r2 - b) * (r2 - b))]

theorem rawEnergy2_symm (r1 r2 : Int) : rawEnergy2 r1 r2 = rawEnergy2 r2 r1 :=
  Int.add_comm (r1 * r1) (r2 * r2)

theorem rawEnergy2_even (r1 r2 : Int) : rawEnergy2 (-r1) (-r2) = rawEnergy2 r1 r2 := by
  unfold rawEnergy2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem rawEnergy2_scale (k r1 r2 : Int) : rawEnergy2 (k * r1) (k * r2) = k * k * rawEnergy2 r1 r2 := by
  unfold rawEnergy2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf r1, hf r2, <- Int.mul_add (k * k) (r1 * r1) (r2 * r2)]

theorem baseShift2_scale (k r1 r2 b : Int) :
    baseShift2 (k * r1) (k * r2) (k * b) = k * k * baseShift2 r1 r2 b := by
  unfold baseShift2
  rw [<- Int.mul_sub k r1 b, <- Int.mul_sub k r2 b]
  exact rawEnergy2_scale k (r1 - b) (r2 - b)

theorem score_grad_zero_baseline_eq (s b : Int) (hs : s = 0) : s * b = 0 := by
  rw [hs, Int.zero_mul]

theorem loo_multiplier_pos {n : Int} (hn : 1 < n) : 0 < n - 1 :=
  Int.sub_pos.mpr hn

end SwarmCounterfactualCredit
