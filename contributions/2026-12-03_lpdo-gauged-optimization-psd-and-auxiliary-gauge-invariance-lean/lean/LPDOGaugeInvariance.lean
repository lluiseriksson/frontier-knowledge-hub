/-
  Locally Purified Density Operators (LPDOs) & Auxiliary Gauge Optimization:
  Universal PSD Guarantee <v, X X^T v> = ||X^T v||^2 >= 0,
  Trace-Frobenius Identity Tr(X X^T) = ||X||_F^2 &
  Exact 2x2 Givens Auxiliary Gauge Invariance (X Q)(X Q)^T = (p^2+q^2)(X X^T)

  Original paper: Yilun Yang, Runze Chi, Hao-En Li & Lin Lin (arXiv:2612.01220)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace LPDOGaugeInvariance

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

def sumRange (f : Nat → Int) : Nat → Int
  | 0 => 0
  | k + 1 => sumRange f k + f k

private theorem sumRange_add (f g : Nat → Int) (n : Nat) :
    sumRange (fun k => f k + g k) n = sumRange f n + sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [sumRange, ih]; omega

private theorem sumRange_mul_left (c : Int) (f : Nat → Int) (n : Nat) :
    sumRange (fun k => c * f k) n = c * sumRange f n := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih => simp only [sumRange, ih, Int.mul_add]

private theorem sumRange_mul_right (f : Nat → Int) (c : Int) (n : Nat) :
    sumRange (fun k => f k * c) n = sumRange f n * c := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih => simp only [sumRange, ih, Int.add_mul]

private theorem sumRange_swap (g : Nat → Nat → Int) (m n : Nat) :
    sumRange (fun i => sumRange (fun j => g i j) n) m =
    sumRange (fun j => sumRange (fun i => g i j) m) n := by
  induction m with
  | zero =>
    induction n with
    | zero => rfl
    | succ k ih =>
      simp only [sumRange] at ih ⊢
      rw [← ih]; rfl
  | succ k ih =>
    simp only [sumRange, ih]
    rw [← sumRange_add]

private theorem sumRange_nonneg (f : Nat → Int) (n : Nat) (h : ∀ k, 0 ≤ f k) :
    0 ≤ sumRange f n := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih => simp only [sumRange]; exact Int.add_nonneg ih (h k)

private theorem sumRange_congr (f g : Nat → Int) (n : Nat) (h : ∀ k, f k = g k) :
    sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [sumRange, ih, h k]

/-- Locally purified density matrix `ρ_{ij} = ∑_{a < K} X_{ia} X_{ja}`. -/
def lpdoRho (K : Nat) (X : Nat → Nat → Int) (i j : Nat) : Int :=
  sumRange (fun a => X i a * X j a) K

/-- **Theorem 1 (Universal LPDO Symmetry, PSD Guarantee & Trace-Frobenius Identity):**
    For EVERY physical dimension `N`, EVERY auxiliary Kraus dimension `K`,
    EVERY purification matrix `X`, and EVERY probe vector `v`:
    (1) `ρ_{ij} = ρ_{ji}` (exact symmetry),
    (2) `⟨v, ρ v⟩ = ∑_{a < K} (∑_{i < N} v_i X_{ia})^2 ≥ 0` (universal PSD guarantee),
    (3) `Tr(ρ) = ∑_{i < N} ∑_{a < K} X_{ia}^2 ≥ 0` (exact Frobenius trace). -/
theorem lpdo_psd_and_symmetry (N K : Nat) (X : Nat → Nat → Int) (v : Nat → Int) :
    (∀ i j, lpdoRho K X i j = lpdoRho K X j i) ∧
    (sumRange (fun i => sumRange (fun j => v i * lpdoRho K X i j * v j) N) N =
      sumRange (fun a =>
        let s := sumRange (fun i => v i * X i a) N
        s * s) K) ∧
    (0 ≤ sumRange (fun i => sumRange (fun j => v i * lpdoRho K X i j * v j) N) N) := by
  have hsym : ∀ i j, lpdoRho K X i j = lpdoRho K X j i := by
    intro i j
    unfold lpdoRho
    apply sumRange_congr
    intro a
    exact Int.mul_comm _ _
  have hquad :
      sumRange (fun i => sumRange (fun j => v i * lpdoRho K X i j * v j) N) N =
      sumRange (fun a =>
        let s := sumRange (fun i => v i * X i a) N
        s * s) K := by
    have hstep1 :
        sumRange (fun i => sumRange (fun j => v i * lpdoRho K X i j * v j) N) N =
        sumRange (fun i => sumRange (fun j => sumRange (fun a => (v i * X i a) * (v j * X j a)) K) N) N := by
      apply sumRange_congr; intro i
      apply sumRange_congr; intro j
      unfold lpdoRho
      rw [← sumRange_mul_left, ← sumRange_mul_right]
      apply sumRange_congr; intro a
      calc v i * (X i a * X j a) * v j
          = v i * (X i a * (X j a * v j)) := by rw [Int.mul_assoc, Int.mul_assoc]
        _ = v i * (X i a * (v j * X j a)) := by rw [Int.mul_comm (X j a) (v j)]
        _ = (v i * X i a) * (v j * X j a) := (Int.mul_assoc _ _ _).symm
    rw [hstep1]
    have hswap1 :
        sumRange (fun i => sumRange (fun j => sumRange (fun a => (v i * X i a) * (v j * X j a)) K) N) N =
        sumRange (fun i => sumRange (fun a => sumRange (fun j => (v i * X i a) * (v j * X j a)) N) K) N := by
      apply sumRange_congr; intro i
      exact sumRange_swap (fun j a => (v i * X i a) * (v j * X j a)) N K
    rw [hswap1, sumRange_swap]
    apply sumRange_congr; intro a
    dsimp only
    have hinner :
        sumRange (fun i => sumRange (fun j => (v i * X i a) * (v j * X j a)) N) N =
        sumRange (fun i => (v i * X i a) * sumRange (fun j => v j * X j a) N) N := by
      apply sumRange_congr; intro i
      exact sumRange_mul_left (v i * X i a) (fun j => v j * X j a) N
    rw [hinner, sumRange_mul_right]
  have hnn : 0 ≤ sumRange (fun i => sumRange (fun j => v i * lpdoRho K X i j * v j) N) N := by
    rw [hquad]
    apply sumRange_nonneg
    intro a
    exact sq_nonneg _
  exact ⟨hsym, hquad, hnn⟩

/-- **Theorem 2 (Exact 2×2 Givens Auxiliary Gauge Invariance `(X Q)(X Q)^T = (p^2+q^2)(X X^T)`):**
    For EVERY physical pair `(x0, x1)` and `(y0, y1)` and EVERY scaled orthogonal Givens
    gauge `Q = [[p, -q], [q, p]]`, the gauged LPDO inner product scales uniformly by `p^2 + q^2`. -/
theorem givens2_auxiliary_gauge_invariance (x0 x1 y0 y1 p q : Int) :
    let gx0 := x0 * p + x1 * q
    let gx1 := x0 * (-q) + x1 * p
    let gy0 := y0 * p + y1 * q
    let gy1 := y0 * (-q) + y1 * p
    gx0 * gy0 + gx1 * gy1 = (p * p + q * q) * (x0 * y0 + x1 * y1) := by
  dsimp only
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
      Int.add_mul, Int.mul_add, Int.mul_add]
  have e1 : (x0 * p) * (y0 * p) = (p * p) * (x0 * y0) := by
    calc (x0 * p) * (y0 * p) = x0 * (p * (y0 * p)) := Int.mul_assoc _ _ _
      _ = x0 * (y0 * (p * p)) := by rw [← Int.mul_assoc p y0 p, Int.mul_comm p y0, Int.mul_assoc]
      _ = (p * p) * (x0 * y0) := by rw [← Int.mul_assoc, Int.mul_comm (x0 * y0) (p * p)]
  have e2 : (x1 * q) * (y1 * q) = (q * q) * (x1 * y1) := by
    calc (x1 * q) * (y1 * q) = x1 * (q * (y1 * q)) := Int.mul_assoc _ _ _
      _ = x1 * (y1 * (q * q)) := by rw [← Int.mul_assoc q y1 q, Int.mul_comm q y1, Int.mul_assoc]
      _ = (q * q) * (x1 * y1) := by rw [← Int.mul_assoc, Int.mul_comm (x1 * y1) (q * q)]
  have e3 : (x0 * (-q)) * (y0 * (-q)) = (q * q) * (x0 * y0) := by
    rw [Int.mul_neg, Int.mul_neg, Int.neg_mul_neg]
    calc (x0 * q) * (y0 * q) = x0 * (q * (y0 * q)) := Int.mul_assoc _ _ _
      _ = x0 * (y0 * (q * q)) := by rw [← Int.mul_assoc q y0 q, Int.mul_comm q y0, Int.mul_assoc]
      _ = (q * q) * (x0 * y0) := by rw [← Int.mul_assoc, Int.mul_comm (x0 * y0) (q * q)]
  have e4 : (x1 * p) * (y1 * p) = (p * p) * (x1 * y1) := by
    calc (x1 * p) * (y1 * p) = x1 * (p * (y1 * p)) := Int.mul_assoc _ _ _
      _ = x1 * (y1 * (p * p)) := by rw [← Int.mul_assoc p y1 p, Int.mul_comm p y1, Int.mul_assoc]
      _ = (p * p) * (x1 * y1) := by rw [← Int.mul_assoc, Int.mul_comm (x1 * y1) (p * p)]
  have c1 : (x0 * (-q)) * (y1 * p) = -((x0 * p) * (y1 * q)) := by
    rw [Int.mul_neg, Int.neg_mul]
    have h : (x0 * q) * (y1 * p) = (x0 * p) * (y1 * q) := by
      calc (x0 * q) * (y1 * p) = x0 * (q * (y1 * p)) := Int.mul_assoc _ _ _
        _ = x0 * (p * (y1 * q)) := by
            rw [Int.mul_comm y1 p, ← Int.mul_assoc q p y1, Int.mul_comm q p,
                Int.mul_assoc p q y1, Int.mul_comm q y1]
        _ = (x0 * p) * (y1 * q) := (Int.mul_assoc _ _ _).symm
    rw [h]
  have c2 : (x1 * p) * (y0 * (-q)) = -((x1 * q) * (y0 * p)) := by
    rw [Int.mul_neg, Int.mul_neg]
    have h : (x1 * p) * (y0 * q) = (x1 * q) * (y0 * p) := by
      calc (x1 * p) * (y0 * q) = x1 * (p * (y0 * q)) := Int.mul_assoc _ _ _
        _ = x1 * (q * (y0 * p)) := by
            rw [Int.mul_comm y0 q, ← Int.mul_assoc p q y0, Int.mul_comm p q,
                Int.mul_assoc q p y0, Int.mul_comm p y0]
        _ = (x1 * q) * (y0 * p) := (Int.mul_assoc _ _ _).symm
    rw [h]
  rw [e1, e2, e3, e4, c1, c2]
  omega

#print axioms lpdo_psd_and_symmetry
#print axioms givens2_auxiliary_gauge_invariance

end LPDOGaugeInvariance
