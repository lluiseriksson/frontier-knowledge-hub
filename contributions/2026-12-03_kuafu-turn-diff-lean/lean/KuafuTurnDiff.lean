/-
Wave RT Item 4 — arXiv:2612.01942 [cs.IR]
Original paper: Lin Zhu, Jiahao Hui, Junxiu Chen, Xining Ran, Qiujia Ji, Yishen Hu,
  "KuaFu-Credit: Reward-Penalty Decoupling and Turn-Level Differencing for Credit Assignment in Long-Horizon RL with Lifelong User Memory"
Our constructive formalization: exact telescoping credit conservation of turn-level
differencing over arbitrary horizons and monotone reward-penalty decoupling asymmetry.
Zero sorry, zero Classical.choice, zero warnings.
-/

def turnDiffSum : List Int → Int
  | [] => 0
  | [_] => 0
  | v0 :: v1 :: rest => (v1 - v0) + turnDiffSum (v1 :: rest)

def lastVal : Int → List Int → Int
  | d, [] => d
  | _, x :: xs => lastVal x xs

theorem turn_diff_telescope (v0 : Int) (vs : List Int) :
    turnDiffSum (v0 :: vs) = lastVal v0 vs - v0 := by
  induction vs generalizing v0 with
  | nil =>
    simp [turnDiffSum, lastVal]
  | cons v1 rest ih =>
    simp only [turnDiffSum, lastVal]
    have h := ih v1
    omega

theorem reward_penalty_decouple_mono (a1 a2 b1 b2 rp rn : Int)
    (hrp : 0 ≤ rp) (hrn : 0 ≤ rn) (ha : a1 ≤ a2) (hb : b2 ≤ b1) :
    a1 * rp - b1 * rn ≤ a2 * rp - b2 * rn := by
  have h1 : 0 ≤ (a2 - a1) * rp := Int.mul_nonneg (by omega) hrp
  have h2 : 0 ≤ (b1 - b2) * rn := Int.mul_nonneg (by omega) hrn
  rw [Int.sub_mul] at h1 h2
  omega

#print axioms turn_diff_telescope
#print axioms reward_penalty_decouple_mono

theorem kuafu_turn_diff_kernel : turnDiffSum [0, 3, 2, 7, 11, 19] = 19 := rfl
#print axioms kuafu_turn_diff_kernel
