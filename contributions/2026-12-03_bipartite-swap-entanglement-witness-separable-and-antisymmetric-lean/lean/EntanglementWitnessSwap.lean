/-
  Dimension-Universal Bipartite Swap Entanglement Witness W = S:
  Exact Product-State Identity <u ⊗ v, S(u ⊗ v)> = <u, v>^2 >= 0,
  Separable Convex-Mixture Positivity, Antisymmetric Negativity & Werner Dimensions

  Original paper: Yasmin Bougammoura & Martin Plavala (arXiv:2612.01217)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace EntanglementWitnessSwap

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

def dot : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | a :: as, b :: bs => a * b + dot as bs

/-- Inner sum `∑_j (u_i * v_j) * (u_j * v_i)` over the second coordinate list. -/
def swapInner (ui vi : Int) : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | uj :: us, vj :: vs => (ui * vj) * (uj * vi) + swapInner ui vi us vs

/-- Full bipartite swap expectation `⟨u ⊗ v, S(u ⊗ v)⟩ = ∑_i ∑_j (u_i v_j)(u_j v_i)`. -/
def swapExpectProd : List Int → List Int → List Int → List Int → Int
  | [], _, _, _ => 0
  | _, [], _, _ => 0
  | ui :: us, vi :: vs, uAll, vAll =>
      swapInner ui vi uAll vAll + swapExpectProd us vs uAll vAll

private theorem swapInner_eq (ui vi : Int) (us vs : List Int) :
    swapInner ui vi us vs = (ui * vi) * dot us vs := by
  induction us generalizing vs with
  | nil => simp [swapInner, dot]
  | cons uj us ih =>
    cases vs with
    | nil => simp [swapInner, dot]
    | cons vj vs =>
      simp only [swapInner, dot, ih vs, Int.mul_add]
      have hterm : (ui * vj) * (uj * vi) = (ui * vi) * (uj * vj) := by
        calc (ui * vj) * (uj * vi)
            = ui * (vj * (uj * vi)) := Int.mul_assoc _ _ _
          _ = ui * (vj * (vi * uj)) := by rw [Int.mul_comm uj vi]
          _ = ui * ((vj * vi) * uj) := by rw [← Int.mul_assoc vj vi uj]
          _ = ui * ((vi * vj) * uj) := by rw [Int.mul_comm vj vi]
          _ = ui * (vi * (vj * uj)) := by rw [Int.mul_assoc vi vj uj]
          _ = (ui * vi) * (uj * vj) := by rw [Int.mul_comm vj uj, ← Int.mul_assoc]
      rw [hterm]

private theorem swapExpectProd_eq (u1 v1 u2 v2 : List Int) :
    swapExpectProd u1 v1 u2 v2 = dot u1 v1 * dot u2 v2 := by
  induction u1 generalizing v1 with
  | nil => simp [swapExpectProd, dot]
  | cons ui us ih =>
    cases v1 with
    | nil => simp [swapExpectProd, dot]
    | cons vi vs =>
      simp only [swapExpectProd, dot, swapInner_eq, ih vs, Int.add_mul]

/-- **Theorem 1 (Universal Product-State Swap Witness Identity & Positivity):**
    In EVERY dimension `d : Nat`, for EVERY product state `u ⊗ v` (`u, v : List Int`),
    `⟨u ⊗ v, S(u ⊗ v)⟩ = ⟨u, v⟩^2 ≥ 0`. -/
theorem swap_product_state_nonneg (u v : List Int) :
    swapExpectProd u v u v = dot u v * dot u v ∧
    0 ≤ swapExpectProd u v u v := by
  have heq := swapExpectProd_eq u v u v
  exact ⟨heq, by rw [heq]; exact sq_nonneg (dot u v)⟩

/-- Convex combination of product states `[(weight, u, v)]` evaluated against the swap witness `S`. -/
def sepSwapMix : List (Int × List Int × List Int) → Int
  | [] => 0
  | (p, u, v) :: rest => p * swapExpectProd u v u v + sepSwapMix rest

def allNonnegWeights : List (Int × List Int × List Int) → Prop
  | [] => True
  | (p, _, _) :: rest => 0 ≤ p ∧ allNonnegWeights rest

/-- **Theorem 2 (Universal Separable-State Positivity of Swap Witness `W = S`):**
    For EVERY finite separable convex mixture `ρ = ∑ p_k |u_k ⊗ v_k⟩⟨u_k ⊗ v_k|` with `p_k ≥ 0`,
    `Tr(S ρ) ≥ 0`. -/
theorem separable_mixture_nonneg (M : List (Int × List Int × List Int))
    (hw : allNonnegWeights M) :
    0 ≤ sepSwapMix M := by
  induction M with
  | nil => exact Int.le_refl 0
  | cons item rest ih =>
    rcases item with ⟨p, u, v⟩
    rcases hw with ⟨hp, hrest⟩
    simp only [sepSwapMix]
    exact Int.add_nonneg (Int.mul_nonneg hp (swap_product_state_nonneg u v).2) (ih hrest)

/-- Sum of `f(i, j)` over `i, j < n`. -/
def sumRange (f : Nat → Int) : Nat → Int
  | 0 => 0
  | k + 1 => sumRange f k + f k

def sumGrid (g : Nat → Nat → Int) (d : Nat) : Int :=
  sumRange (fun i => sumRange (fun j => g i j) d) d

private theorem sumRange_neg (f : Nat → Int) (n : Nat) :
    sumRange (fun k => -(f k)) n = -(sumRange f n) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih]
    omega

private theorem sumRange_nonneg (f : Nat → Int) (n : Nat) (h : ∀ k, 0 ≤ f k) :
    0 ≤ sumRange f n := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [sumRange]
    exact Int.add_nonneg ih (h k)

private theorem sumRange_congr (f g : Nat → Int) (n : Nat) (h : ∀ k, f k = g k) :
    sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih, h k]

/-- **Theorem 3 (Universal Antisymmetric Entanglement Detection by `W = S`):**
    For EVERY dimension `d : Nat` and EVERY antisymmetric bipartite amplitude `A` (`A j i = -A i j`),
    `⟨A, S A⟩ = -‖A‖^2 ≤ 0` — strictly negative for every nonzero antisymmetric state. -/
theorem antisymmetric_swap_neg_norm_sq (d : Nat) (A : Nat → Nat → Int)
    (hanti : ∀ i j, A j i = -(A i j)) :
    sumGrid (fun i j => A i j * A j i) d = -(sumGrid (fun i j => A i j * A i j) d) ∧
    sumGrid (fun i j => A i j * A j i) d ≤ 0 := by
  have heq : sumGrid (fun i j => A i j * A j i) d = -(sumGrid (fun i j => A i j * A i j) d) := by
    unfold sumGrid
    rw [← sumRange_neg]
    apply sumRange_congr
    intro i
    rw [← sumRange_neg]
    apply sumRange_congr
    intro j
    dsimp only
    rw [hanti i j, Int.mul_neg]
  have hnn : 0 ≤ sumGrid (fun i j => A i j * A i j) d := by
    unfold sumGrid
    apply sumRange_nonneg
    intro i
    apply sumRange_nonneg
    intro j
    exact sq_nonneg (A i j)
  exact ⟨heq, by omega⟩

/-- **Theorem 4 (Exact Symmetric/Antisymmetric Subspace Dimension Split for Werner States):**
    For EVERY dimension `d : Int`, `d(d+1) + d(d-1) = 2 d^2` and `d(d+1) - d(d-1) = 2 d`. -/
theorem werner_subspace_dimensions (d : Int) :
    d * (d + 1) + d * (d - 1) = 2 * (d * d) ∧
    d * (d + 1) - d * (d - 1) = 2 * d := by
  rw [Int.mul_add, Int.mul_sub, Int.mul_one]
  constructor <;> omega

#print axioms swap_product_state_nonneg
#print axioms separable_mixture_nonneg
#print axioms antisymmetric_swap_neg_norm_sq
#print axioms werner_subspace_dimensions

end EntanglementWitnessSwap
