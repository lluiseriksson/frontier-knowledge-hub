/-
  FLEX-E Embedded Linear Feasibility Solver:
  Dimension-Universal Constructive Farkas Infeasibility Certificate Soundness
  & Phase-I Singleton-Slack Equivalence (A x <= b <-> exists s >= 0, A x + s = b)

  Original paper: Andrea Ghezzi, Jonathan Frey, Anton Pozharskiy, Gianluca Frison & Moritz Diehl
  (arXiv:2612.02120)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace FarkasFlexE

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

private theorem sumRange_zero (n : Nat) : sumRange (fun _ => (0 : Int)) n = 0 := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [sumRange, ih]; rfl

private theorem sumRange_congr (f g : Nat → Int) (n : Nat) (h : ∀ k, k < n → f k = g k) :
    sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

private theorem sumRange_mono (f g : Nat → Int) (n : Nat) (h : ∀ k, k < n → f k ≤ g k) :
    sumRange f n ≤ sumRange g n := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [sumRange]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h k (Nat.lt_succ_self k)
    omega

/-- Bilinear transpose identity `y^T (A x) = (A^T y)^T x` for arbitrary dimensions `m, n`. -/
theorem bilinear_transpose_identity (m n : Nat) (A : Nat → Nat → Int) (x y : Nat → Int) :
    sumRange (fun i => y i * sumRange (fun j => A i j * x j) n) m =
    sumRange (fun j => sumRange (fun i => y i * A i j) m * x j) n := by
  have h1 :
      sumRange (fun i => y i * sumRange (fun j => A i j * x j) n) m =
      sumRange (fun i => sumRange (fun j => (y i * A i j) * x j) n) m := by
    apply sumRange_congr; intro i _
    rw [← sumRange_mul_left]
    apply sumRange_congr; intro j _
    exact (Int.mul_assoc _ _ _).symm
  rw [h1, sumRange_swap]
  apply sumRange_congr; intro j _
  exact sumRange_mul_right (fun i => y i * A i j) (x j) m

/-- **Theorem 1 (Dimension-Universal Constructive Farkas Certificate Soundness):**
    For EVERY `m × n` linear system `A x ≤ b`, if there exists a Farkas certificate `y`
    satisfying `y_i ≥ 0` (`∀ i < m`), `(A^T y)_j = 0` (`∀ j < n`), and `y^T b < 0`,
    then NO vector `x : Nat → Int` can satisfy `A x ≤ b`! -/
theorem farkas_certificate_soundness (m n : Nat) (A : Nat → Nat → Int) (b y : Nat → Int)
    (hy_nn : ∀ i, i < m → 0 ≤ y i)
    (hATy : ∀ j, j < n → sumRange (fun i => y i * A i j) m = 0)
    (hyb : sumRange (fun i => y i * b i) m < 0) :
    ¬∃ x : Nat → Int, ∀ i, i < m → sumRange (fun j => A i j * x j) n ≤ b i := by
  rintro ⟨x, hfeas⟩
  have hle : sumRange (fun i => y i * sumRange (fun j => A i j * x j) n) m ≤
             sumRange (fun i => y i * b i) m := by
    apply sumRange_mono
    intro i hi
    have hdiff := Int.mul_nonneg (hy_nn i hi) (by have := hfeas i hi; omega : 0 ≤ b i - sumRange (fun j => A i j * x j) n)
    rw [Int.mul_sub] at hdiff
    omega
  have hzero : sumRange (fun i => y i * sumRange (fun j => A i j * x j) n) m = 0 := by
    rw [bilinear_transpose_identity]
    have hcongr : sumRange (fun j => sumRange (fun i => y i * A i j) m * x j) n =
                  sumRange (fun _ => (0 : Int)) n := by
      apply sumRange_congr; intro j hj
      rw [hATy j hj, Int.zero_mul]
    rw [hcongr, sumRange_zero]
  omega

/-- **Theorem 2 (FLEX-E Phase-I Singleton-Slack Equivalence):**
    A vector `x` satisfies `A x ≤ b` if and only if there exists a nonnegative slack vector
    `s ≥ 0` such that `A x + s = b`. -/
theorem phase1_singleton_slack_iff (m n : Nat) (A : Nat → Nat → Int) (b x : Nat → Int) :
    (∀ i, i < m → sumRange (fun j => A i j * x j) n ≤ b i) ↔
    (∃ s : Nat → Int, ∀ i, i < m → 0 ≤ s i ∧ sumRange (fun j => A i j * x j) n + s i = b i) := by
  constructor
  · intro h
    refine ⟨fun i => b i - sumRange (fun j => A i j * x j) n, fun i hi => ?_⟩
    dsimp only
    have hle := h i hi
    exact ⟨by omega, by omega⟩
  · rintro ⟨s, hs⟩ i hi
    rcases hs i hi with ⟨hnn, heq⟩
    omega

#print axioms bilinear_transpose_identity
#print axioms farkas_certificate_soundness
#print axioms phase1_singleton_slack_iff

end FarkasFlexE
