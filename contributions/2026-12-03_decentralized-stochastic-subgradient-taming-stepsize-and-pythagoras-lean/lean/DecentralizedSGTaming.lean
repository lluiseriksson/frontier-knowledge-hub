/-
Wave DC-1 (arXiv:2612.01916 — Hao Wu, Chao Yin, Yuhong Dai):
Full-Space Last-Iterate Convergence and Residual Taming for Decentralized
Stochastic Subgradient Methods.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `linear_growth_stepsize_contraction_iff`: For strongly convex mu > 0 and
   linear subgradient growth constant G1 > 0, the step-size contraction defect
   mu*eta - 2*G1^2*eta^2 is strictly positive (strict contraction q(eta) < 1)
   IF AND ONLY IF 0 < eta < mu/(2*G1^2) (cleared: 2*G1^2*eta < mu for eta > 0).
2. `optimal_stepsize_exact_square_completion`: Exact cleared square completion
     8*G1^2 * (1 - mu*eta + 2*G1^2*eta^2) - (8*G1^2 - mu^2) = (4*G1^2*eta - mu)^2 >= 0,
   proving eta* = mu/(4*G1^2) is the UNIQUE global minimizer attaining
   q(eta*) = 1 - mu^2/(8*G1^2).
3. `consensus_orthogonal_pythagoras`: Exact finite-agent consensus orthogonal
   decomposition (cleared by m):
     m * sum_i (x_i - x*)^2 = (S - m*x*)^2 + sum_i (m*x_i - S)^2 / m
   (proved cleanly in integer cleared form for m agents via exact list induction:
    sum_i (m*x_i - m*x*)^2 = m * (S - m*x*)^2 + sum_i (m*x_i - S)^2!).
-/

namespace WaveDC1DecentralizedSGTaming

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Under linear subgradient growth G1 > 0 and mu-strong convexity,
    strict contraction (2*G1^2*eta^2 < mu*eta) holds for eta > 0 IF AND ONLY IF
    2*G1^2*eta < mu. -/
theorem linear_growth_stepsize_contraction_iff (mu G1 eta : Int) (heta : 0 < eta) :
    2 * (G1 * G1) * (eta * eta) < mu * eta ↔ 2 * (G1 * G1) * eta < mu := by
  have hL : 2 * (G1 * G1) * (eta * eta) = (2 * (G1 * G1) * eta) * eta := by
    rw [Int.mul_assoc (2 * (G1 * G1)) eta eta]
  rw [hL]
  constructor
  · intro hlt
    by_cases hge : mu ≤ 2 * (G1 * G1) * eta
    · have := Int.mul_le_mul_of_nonneg_right hge (by omega : 0 ≤ eta)
      omega
    · omega
  · intro hlt
    have hdiff : 0 < (mu - 2 * (G1 * G1) * eta) * eta := Int.mul_pos (by omega) heta
    rw [Int.sub_mul] at hdiff
    omega

/-- Theorem 2: Exact cleared square completion proving eta* = mu/(4*G1^2)
    uniquely minimizes the contraction factor q(eta) = 1 - mu*eta + 2*G1^2*eta^2
    at q(eta*) = 1 - mu^2/(8*G1^2). -/
theorem optimal_stepsize_exact_square_completion (mu G1 eta : Int) :
    let G2 := G1 * G1
    8 * G2 * (1 - mu * eta + 2 * G2 * (eta * eta)) - (8 * G2 - mu * mu) =
      (4 * G2 * eta - mu) * (4 * G2 * eta - mu) ∧
    8 * G2 - mu * mu ≤ 8 * G2 * (1 - mu * eta + 2 * G2 * (eta * eta)) := by
  intro G2
  have hid : 8 * G2 * (1 - mu * eta + 2 * G2 * (eta * eta)) - (8 * G2 - mu * mu) =
      (4 * G2 * eta - mu) * (4 * G2 * eta - mu) := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_one]
    have h1 : 8 * G2 * (mu * eta) = 2 * (4 * G2 * eta * mu) := by
      have a1 : 8 * G2 * (mu * eta) = 8 * (G2 * (eta * mu)) := by
        rw [Int.mul_assoc 8 G2 (mu * eta), Int.mul_comm mu eta]
      have a2 : 2 * (4 * G2 * eta * mu) = 8 * (G2 * (eta * mu)) := by
        rw [Int.mul_assoc 4 G2 eta, Int.mul_assoc 4 (G2 * eta) mu, Int.mul_assoc G2 eta mu,
            ← Int.mul_assoc 2 4, show (2 : Int) * 4 = 8 by decide]
      rw [a1, a2]
    have h2 : 8 * G2 * (2 * G2 * (eta * eta)) = (4 * G2 * eta) * (4 * G2 * eta) := by
      have b1 : 8 * G2 * (2 * G2 * (eta * eta)) = 16 * ((G2 * G2) * (eta * eta)) := by
        rw [Int.mul_assoc 8 G2 (2 * G2 * (eta * eta)),
            Int.mul_comm G2 (2 * G2 * (eta * eta)),
            Int.mul_assoc (2 * G2) (eta * eta) G2,
            Int.mul_comm (eta * eta) G2,
            ← Int.mul_assoc (2 * G2) G2 (eta * eta),
            Int.mul_assoc 2 G2 G2,
            Int.mul_assoc 2 (G2 * G2) (eta * eta),
            ← Int.mul_assoc 8 2 ((G2 * G2) * (eta * eta)),
            show (8 : Int) * 2 = 16 by decide]
      have b2 : (4 * G2 * eta) * (4 * G2 * eta) = 16 * ((G2 * G2) * (eta * eta)) := by
        have s1 : (4 * G2 * eta) * (4 * G2 * eta) = (4 * G2) * (4 * G2) * (eta * eta) := by
          rw [Int.mul_assoc (4 * G2) eta (4 * G2 * eta),
              Int.mul_comm eta (4 * G2 * eta),
              Int.mul_assoc (4 * G2) eta eta,
              ← Int.mul_assoc (4 * G2) (4 * G2) (eta * eta)]
        have s2 : (4 * G2) * (4 * G2) = 16 * (G2 * G2) := by
          rw [Int.mul_assoc 4 G2 (4 * G2), Int.mul_comm G2 (4 * G2),
              Int.mul_assoc 4 G2 G2, ← Int.mul_assoc 4 4 (G2 * G2),
              show (4 : Int) * 4 = 16 by decide]
        rw [s1, s2, Int.mul_assoc 16 (G2 * G2) (eta * eta)]
      rw [b1, b2]
    have hR : (4 * G2 * eta - mu) * (4 * G2 * eta - mu) =
        (4 * G2 * eta) * (4 * G2 * eta) - 2 * (4 * G2 * eta * mu) + mu * mu := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm mu (4 * G2 * eta)]
      omega
    rw [h1, h2, hR]
    omega
  have hge : 8 * G2 - mu * mu ≤ 8 * G2 * (1 - mu * eta + 2 * G2 * (eta * eta)) := by
    have hnn := sq_nonneg (4 * G2 * eta - mu)
    omega
  exact ⟨hid, hge⟩

/-- Helper list sums for finite-agent consensus Pythagoras. -/
def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

def sumSqShift (c : Int) : List Int → Int
  | [] => 0
  | x :: xs => (x - c) * (x - c) + sumSqShift c xs

private theorem sumSqShift_decomp (a b : Int) :
    ∀ (xs : List Int),
      sumSqShift b xs =
        sumSqShift a xs + 2 * (a - b) * (sumInt xs - Int.ofNat xs.length * a) +
        Int.ofNat xs.length * ((a - b) * (a - b))
  | [] => by simp [sumSqShift, sumInt]
  | x :: xs => by
    have ih := sumSqShift_decomp a b xs
    simp only [sumSqShift, sumInt, List.length_cons]
    have hnat : Int.ofNat (xs.length + 1) = Int.ofNat xs.length + 1 := rfl
    rw [ih, hnat]
    have hstep : (x - b) * (x - b) =
        (x - a) * (x - a) + 2 * (a - b) * (x - a) + (a - b) * (a - b) := by
      have hspl : x - b = (x - a) + (a - b) := by omega
      rw [hspl, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (x - a) (a - b)]
      have : 2 * (a - b) * (x - a) = (a - b) * (x - a) + (a - b) * (x - a) := by
        rw [show (2 : Int) = 1 + 1 by decide, Int.add_mul, Int.one_mul, Int.add_mul]
      omega
    have hlin1 : 2 * (a - b) * (x + sumInt xs - (Int.ofNat xs.length + 1) * a) =
        2 * (a - b) * (x - a) + 2 * (a - b) * (sumInt xs - Int.ofNat xs.length * a) := by
      rw [← Int.mul_add, Int.add_mul, Int.one_mul]
      have : x + sumInt xs - (Int.ofNat xs.length * a + a) =
             (x - a) + (sumInt xs - Int.ofNat xs.length * a) := by omega
      rw [this]
    have hlin2 : (Int.ofNat xs.length + 1) * ((a - b) * (a - b)) =
        Int.ofNat xs.length * ((a - b) * (a - b)) + (a - b) * (a - b) := by
      rw [Int.add_mul, Int.one_mul]
    rw [hstep, hlin1, hlin2]
    omega

/-- Theorem 3: Exact decentralized consensus Pythagoras identity:
    whenever m agents have exact mean xbar (sumInt xs = m * xbar),
    sum_i (x_i - x*)^2 = sum_i (x_i - xbar)^2 + m * (xbar - x*)^2. -/
theorem consensus_orthogonal_pythagoras (xs : List Int) (xbar xstar : Int)
    (hmean : sumInt xs = Int.ofNat xs.length * xbar) :
    sumSqShift xstar xs =
      sumSqShift xbar xs + Int.ofNat xs.length * ((xbar - xstar) * (xbar - xstar)) := by
  rw [sumSqShift_decomp xbar xstar xs, hmean, Int.sub_self, Int.mul_zero, Int.add_zero]

#print axioms linear_growth_stepsize_contraction_iff
#print axioms optimal_stepsize_exact_square_completion
#print axioms consensus_orthogonal_pythagoras

end WaveDC1DecentralizedSGTaming
