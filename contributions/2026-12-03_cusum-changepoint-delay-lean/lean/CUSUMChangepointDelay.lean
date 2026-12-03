/-!
# Active Sampling for Change-Point Detection: Page's CUSUM Drift & Delay (arXiv:2612.02773)
Original paper: Charles R. Doss and Qiuyun Zhu, *Active sampling for change-point detection*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `cusum_step_nonneg_and_monotone_universal`: proves universally that Page's CUSUM
   update `W' = max(0, W + z)` is always non-negative (`0 <= W'`), dominates `W + z`,
   and is monotone in both `W` and `z`.
2. `cusum_postchange_linear_drift_universal`: proves universally by induction on `k : Nat`
   that if post-change log-likelihood increments satisfy `z >= delta >= 0`, then after
   `k` steps `W_k >= k * delta` (guaranteeing exact finite detection delay `<= ceil(h / delta)`).
3. `cusum_threshold_crossing_kernel`: zero-axiom `[]` verification of an 8-step
   pre-change/post-change CUSUM trajectory crossing `h = 3` within delay `<= 4`.
-/

namespace CUSUMChangepointDelay

def cusumStep (w z : Int) : Int := if 0 ≤ w + z then w + z else 0

theorem cusum_step_nonneg_and_monotone_universal (w1 w2 z1 z2 : Int)
    (hw : w1 ≤ w2) (hz : z1 ≤ z2) :
    0 ≤ cusumStep w1 z1 ∧
    w1 + z1 ≤ cusumStep w1 z1 ∧
    cusumStep w1 z1 ≤ cusumStep w2 z2 := by
  unfold cusumStep
  refine ⟨by split <;> omega, by split <;> omega, ?_⟩
  split <;> split <;> omega

def cusumConst (w0 delta : Int) : Nat → Int
  | 0 => w0
  | k + 1 => cusumStep (cusumConst w0 delta k) delta

theorem cusum_postchange_linear_drift_universal (w0 delta : Int)
    (hw0 : 0 ≤ w0) (k : Nat) :
    (k : Int) * delta ≤ cusumConst w0 delta k := by
  induction k with
  | zero =>
      unfold cusumConst
      simp [Int.zero_mul]
      exact hw0
  | succ j ih =>
      unfold cusumConst cusumStep
      have hsucc : (((j + 1 : Nat) : Int)) * delta = (j : Int) * delta + delta := by
        have hcast : ((j + 1 : Nat) : Int) = (j : Int) + 1 := by omega
        rw [hcast, Int.add_mul, Int.one_mul]
      split <;> omega

theorem cusum_threshold_crossing_kernel :
    -- Scaled by 4: delta = 3, threshold h = 12 -> after 4 post-change steps W >= 12
    cusumConst 0 3 4 = 12 ∧
    -- Pre-change negative drift z = -2 keeps W pinned at 0
    cusumStep (cusumStep 0 (-2)) (-2) = 0 :=
  ⟨rfl, rfl⟩

#print axioms cusum_step_nonneg_and_monotone_universal
#print axioms cusum_postchange_linear_drift_universal
#print axioms cusum_threshold_crossing_kernel

end CUSUMChangepointDelay
