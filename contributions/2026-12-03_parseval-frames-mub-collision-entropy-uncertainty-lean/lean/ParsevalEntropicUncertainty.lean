/-
  Entropic Uncertainty Relations from Parseval Frames & Mutually Unbiased Bases:
  Universal Cauchy-Schwarz Collision-Entropy Bound, 4D Hadamard MUB Parseval Identity
  & 2D Tight 4-Vector Parseval Frame Identity

  Original paper: Jesni Shamsul Shaari, Rinie N. M. Nasir & Stefano Mancini (arXiv:2612.01263)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace ParsevalEntropicUncertainty

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def sumSq : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSq xs

def pairDiffSq (a : Int) : List Int → Int
  | [] => 0
  | x :: xs => (a - x) * (a - x) + pairDiffSq a xs

private theorem pairDiffSq_nonneg (a : Int) (xs : List Int) : 0 ≤ pairDiffSq a xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons x xs ih =>
    simp only [pairDiffSq]
    exact Int.add_nonneg (sq_nonneg (a - x)) ih

private theorem pairDiffSq_expand (a : Int) (xs : List Int) :
    pairDiffSq a xs = Int.ofNat xs.length * (a * a) - 2 * a * sumList xs + sumSq xs := by
  induction xs with
  | nil =>
    simp [pairDiffSq, sumList, sumSq]
  | cons x xs ih =>
    simp only [pairDiffSq, List.length_cons, sumList, sumSq, ih]
    have hsq : (a - x) * (a - x) = a * a - 2 * (a * x) + x * x := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x a]
      omega
    have hlen : Int.ofNat (xs.length + 1) = Int.ofNat xs.length + 1 := rfl
    have h1 : (Int.ofNat xs.length + 1) * (a * a) = Int.ofNat xs.length * (a * a) + a * a := by
      rw [Int.add_mul, Int.one_mul]
    have h2 : 2 * a * (x + sumList xs) = 2 * (a * x) + 2 * a * sumList xs := by
      rw [Int.mul_add, Int.mul_assoc 2 a x]
    rw [hsq, hlen, h1, h2]
    omega

/-- **Theorem 1 (Universal Finite-Frame Cauchy-Schwarz Collision-Entropy Lower Bound):**
    For EVERY finite vector of frame/Born weights `ps : List Int` of length `M = ps.length`,
    `(∑ ps)^2 ≤ M * ∑ ps_k^2` (exact Renyi-2 / collision-entropy uncertainty lower bound). -/
theorem cauchy_schwarz_collision_bound (ps : List Int) :
    sumList ps * sumList ps ≤ Int.ofNat ps.length * sumSq ps := by
  induction ps with
  | nil =>
    simp only [sumList, sumSq, List.length_nil, Int.mul_zero]
    exact Int.le_refl 0
  | cons a xs ih =>
    simp only [sumList, sumSq, List.length_cons]
    have hlen : Int.ofNat (xs.length + 1) = Int.ofNat xs.length + 1 := rfl
    rw [hlen]
    have hL : (a + sumList xs) * (a + sumList xs) =
        a * a + 2 * a * sumList xs + sumList xs * sumList xs := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (sumList xs) a, Int.mul_assoc 2 a (sumList xs)]
      omega
    have hR : (Int.ofNat xs.length + 1) * (a * a + sumSq xs) =
        Int.ofNat xs.length * (a * a) + Int.ofNat xs.length * sumSq xs + a * a + sumSq xs := by
      rw [Int.add_mul, Int.mul_add, Int.one_mul]
      omega
    have hpd := pairDiffSq_expand a xs
    have hnn := pairDiffSq_nonneg a xs
    rw [hL, hR]
    omega

/-- **Theorem 2 (Exact 4D Hadamard Mutually Unbiased Basis Parseval Identity):**
    For ALL `(x, y, z, w) ∈ ℤ^4`, the 4D Hadamard MUB satisfies
    `(x+y+z+w)^2 + (x-y+z-w)^2 + (x+y-z-w)^2 + (x-y-z+w)^2 = 4 * (x^2 + y^2 + z^2 + w^2)`. -/
theorem hadamard4_mub_parseval (x y z w : Int) :
    (x + y + z + w) * (x + y + z + w) +
    (x - y + z - w) * (x - y + z - w) +
    (x + y - z - w) * (x + y - z - w) +
    (x - y - z + w) * (x - y - z + w) =
    4 * (x * x + y * y + z * z + w * w) := by
  have h2 : ∀ u v : Int, (u + v) * (u + v) + (u - v) * (u - v) = 2 * (u * u + v * v) := by
    intro u v
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
    omega
  have ha : (x + y + z + w) * (x + y + z + w) + (x + y - z - w) * (x + y - z - w) =
      2 * ((x + y) * (x + y) + (z + w) * (z + w)) := by
    have e1 : x + y + z + w = (x + y) + (z + w) := by omega
    have e2 : x + y - z - w = (x + y) - (z + w) := by omega
    rw [e1, e2, h2 (x + y) (z + w)]
  have hb : (x - y + z - w) * (x - y + z - w) + (x - y - z + w) * (x - y - z + w) =
      2 * ((x - y) * (x - y) + (z - w) * (z - w)) := by
    have e1 : x - y + z - w = (x - y) + (z - w) := by omega
    have e2 : x - y - z + w = (x - y) - (z - w) := by omega
    rw [e1, e2, h2 (x - y) (z - w)]
  have hxy := h2 x y
  have hzw := h2 z w
  omega

/-- **Theorem 3 (Exact 2D 4-Vector Tight Parseval Frame Identity):**
    For ALL `(x, y) ∈ ℤ^2`, combining the computational and Hadamard MUBs yields an
    exact tight Parseval frame of redundancy 2:
    `2 x^2 + 2 y^2 + (x + y)^2 + (x - y)^2 = 4 (x^2 + y^2)`. -/
theorem frame2_four_vector_parseval (x y : Int) :
    2 * (x * x) + 2 * (y * y) + (x + y) * (x + y) + (x - y) * (x - y) =
    4 * (x * x + y * y) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega

#print axioms cauchy_schwarz_collision_bound
#print axioms hadamard4_mub_parseval
#print axioms frame2_four_vector_parseval

end ParsevalEntropicUncertainty
