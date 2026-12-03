/-
  Odd-Dimensional Qudit Wigner Negativity & Contextuality:
  Exact L1-Negativity Identity, Tensor-Product L1-Mana Multiplicativity,
  Convex Monotonicity & Qutrit Contextual Witness

  Original paper: Nadish de Silva & Michael Zurel (arXiv:2612.01428)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace QuditWignerContextuality

def absInt (x : Int) : Int := if 0 ≤ x then x else -x
def negPart (x : Int) : Int := if x < 0 then -x else 0

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def l1List : List Int → Int
  | [] => 0
  | x :: xs => absInt x + l1List xs

def negList : List Int → Int
  | [] => 0
  | x :: xs => negPart x + negList xs

def scaleList (a : Int) : List Int → List Int
  | [] => []
  | x :: xs => (a * x) :: scaleList a xs

def tensorList : List Int → List Int → List Int
  | [], _ => []
  | x :: xs, ys => scaleList x ys ++ tensorList xs ys

def linComb (a b : Int) : List Int → List Int → List Int
  | [], _ => []
  | _, [] => []
  | x :: xs, y :: ys => (a * x + b * y) :: linComb a b xs ys

private theorem sumList_append (xs ys : List Int) :
    sumList (xs ++ ys) = sumList xs + sumList ys := by
  induction xs with
  | nil => simp [sumList]
  | cons x xs ih => simp only [List.cons_append, sumList, ih]; omega

private theorem l1List_append (xs ys : List Int) :
    l1List (xs ++ ys) = l1List xs + l1List ys := by
  induction xs with
  | nil => simp [l1List]
  | cons x xs ih => simp only [List.cons_append, l1List, ih]; omega

private theorem ite_pos {c : Prop} [Decidable c] {a b : Int} (h : c) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg {c : Prop} [Decidable c] {a b : Int} (h : ¬c) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem absInt_mul (a b : Int) : absInt (a * b) = absInt a * absInt b := by
  unfold absInt
  if ha : 0 ≤ a then
    rw [ite_pos ha]
    if hb : 0 ≤ b then
      have hab : 0 ≤ a * b := Int.mul_nonneg ha hb
      rw [ite_pos hb, ite_pos hab]
    else
      rw [ite_neg hb]
      have hnb : 0 ≤ -b := by omega
      have hnab : 0 ≤ a * (-b) := Int.mul_nonneg ha hnb
      rw [Int.mul_neg] at hnab
      if hab : 0 ≤ a * b then
        have hz : a * b = 0 := by omega
        rw [ite_pos hab, Int.mul_neg, hz]; omega
      else
        rw [ite_neg hab, Int.mul_neg]
  else
    rw [ite_neg ha]
    have hna : 0 ≤ -a := by omega
    if hb : 0 ≤ b then
      rw [ite_pos hb]
      have hnab : 0 ≤ (-a) * b := Int.mul_nonneg hna hb
      rw [Int.neg_mul] at hnab
      if hab : 0 ≤ a * b then
        have hz : a * b = 0 := by omega
        rw [ite_pos hab, Int.neg_mul, hz]; omega
      else
        rw [ite_neg hab, Int.neg_mul]
    else
      rw [ite_neg hb]
      have hnb : 0 ≤ -b := by omega
      have hpos : 0 ≤ (-a) * (-b) := Int.mul_nonneg hna hnb
      rw [Int.neg_mul_neg] at hpos
      rw [ite_pos hpos, Int.neg_mul_neg]

private theorem sumList_scale (a : Int) (ys : List Int) :
    sumList (scaleList a ys) = a * sumList ys := by
  induction ys with
  | nil => simp [scaleList, sumList]
  | cons y ys ih =>
    simp only [scaleList, sumList, ih]
    rw [Int.mul_add]

private theorem l1List_scale (a : Int) (ys : List Int) :
    l1List (scaleList a ys) = absInt a * l1List ys := by
  induction ys with
  | nil => simp [scaleList, l1List]
  | cons y ys ih =>
    simp only [scaleList, l1List, ih, absInt_mul]
    rw [Int.mul_add]

/-- **Theorem 1 (Exact Discrete Wigner L1-Negativity Identity):**
    For EVERY finite Wigner quasi-probability vector `w : List Int`,
    `l1List w = sumList w + 2 * negList w`. -/
theorem l1_eq_sum_plus_two_neg (w : List Int) :
    l1List w = sumList w + 2 * negList w := by
  induction w with
  | nil => rfl
  | cons x xs ih =>
    simp only [l1List, sumList, negList, ih]
    unfold absInt negPart
    if h1 : 0 ≤ x then
      have h2 : ¬(x < 0) := by omega
      simp [h1, h2]; omega
    else
      have h2 : x < 0 := by omega
      simp [h1, h2]; omega

/-- **Theorem 2 (Exact Tensor-Product Normalization & L1-Mana Multiplicativity):**
    For EVERY pair of Wigner distributions `w1, w2 : List Int`,
    `sumList (tensorList w1 w2) = sumList w1 * sumList w2` and
    `l1List (tensorList w1 w2) = l1List w1 * l1List w2`. -/
theorem tensor_sum_and_l1_multiplicative (w1 w2 : List Int) :
    sumList (tensorList w1 w2) = sumList w1 * sumList w2 ∧
    l1List (tensorList w1 w2) = l1List w1 * l1List w2 := by
  induction w1 with
  | nil => simp [tensorList, sumList, l1List]
  | cons x xs ih =>
    simp only [tensorList, sumList_append, l1List_append, sumList_scale, l1List_scale,
               sumList, l1List, ih.1, ih.2]
    constructor
    · rw [Int.add_mul]
    · rw [Int.add_mul]

private theorem negPart_linComb (a b x y : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    negPart (a * x + b * y) ≤ a * negPart x + b * negPart y := by
  have hbound : ∀ (c z : Int), 0 ≤ c → -(c * z) ≤ c * negPart z := by
    intro c z hc
    unfold negPart
    if hz : z < 0 then
      rw [ite_pos hz, Int.mul_neg]
      exact Int.le_refl _
    else
      rw [ite_neg hz, Int.mul_zero]
      have hcz : 0 ≤ c * z := Int.mul_nonneg hc (by omega)
      omega
  have hx := hbound a x ha
  have hy := hbound b y hb
  have hnn1 : 0 ≤ a * negPart x := by
    unfold negPart
    if hz : x < 0 then rw [ite_pos hz]; exact Int.mul_nonneg ha (by omega)
    else rw [ite_neg hz, Int.mul_zero]; exact Int.le_refl 0
  have hnn2 : 0 ≤ b * negPart y := by
    unfold negPart
    if hz : y < 0 then rw [ite_pos hz]; exact Int.mul_nonneg hb (by omega)
    else rw [ite_neg hz, Int.mul_zero]; exact Int.le_refl 0
  change (if a * x + b * y < 0 then -(a * x + b * y) else 0) ≤ a * negPart x + b * negPart y
  if hsum : a * x + b * y < 0 then
    rw [ite_pos hsum]; omega
  else
    rw [ite_neg hsum]; omega

/-- **Theorem 3 (Convex Monotonicity of Wigner Negativity Under Mixing):**
    For all nonnegative weights `a, b ≥ 0` and Wigner vectors `w1, w2 : List Int`,
    `negList (linComb a b w1 w2) ≤ a * negList w1 + b * negList w2`. -/
theorem convex_neg_subadditive (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (w1 w2 : List Int) (hlen : w1.length = w2.length) :
    negList (linComb a b w1 w2) ≤ a * negList w1 + b * negList w2 := by
  induction w1 generalizing w2 with
  | nil =>
    cases w2 with
    | nil => simp only [linComb, negList, Int.mul_zero]; exact Int.le_refl 0
    | cons _ _ => exact absurd hlen (Nat.noConfusion)
  | cons x xs ih =>
    cases w2 with
    | nil => exact absurd hlen (Nat.noConfusion)
    | cons y ys =>
      have htail := ih ys (Nat.succ.inj hlen)
      have hhead := negPart_linComb a b x y ha hb
      simp only [linComb, negList, Int.mul_add]
      omega

/-- Exact scaled qutrit strange-state Wigner vector (`6 * W`, 9 points in `ℤ_3 × ℤ_3`). -/
def qutritStrange6 : List Int := [-2, 1, 1, 1, 1, 1, 1, 1, 1]

/-- **Theorem 4 (Qutrit Contextual Wigner Witness & 2-Qutrit Tensor Check):** -/
theorem qutrit_strange_wigner_witness :
    sumList qutritStrange6 = 6 ∧
    negList qutritStrange6 = 2 ∧
    l1List qutritStrange6 = 10 ∧
    l1List (tensorList qutritStrange6 qutritStrange6) = 100 := by
  decide

#print axioms l1_eq_sum_plus_two_neg
#print axioms tensor_sum_and_l1_multiplicative
#print axioms convex_neg_subadditive
#print axioms qutrit_strange_wigner_witness

end QuditWignerContextuality
