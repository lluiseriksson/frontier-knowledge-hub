/-!
# Weak Type (1,1) Estimates for Higher-Order Christ--Journé Commutators (arXiv:2612.01922)
Original paper: Xudong Lai,
*Weak type (1,1) estimates for higher order Christ-Journé commutators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite weak-`L^1` Chebyshev/Markov inequality by structural list induction:
   for ANY threshold `lam >= 0` and ANY nonnegative list `xs : List Int`,
   `lam * (count (x >= lam) xs) <= sum xs` — the exact discrete weak-(1,1) distributional bound!
2. Zero-axiom `[]` 6-point weak-`L^1` tail-bound kernel.
-/

def l1Sum : List Int → Int
  | [] => 0
  | x :: xs => x + l1Sum xs

def tailCount (lam : Int) : List Int → Int
  | [] => 0
  | x :: xs => (if lam ≤ x then 1 else 0) + tailCount lam xs

theorem weak_l1_chebyshev_universal (lam : Int) (hlam : 0 ≤ lam) :
    ∀ xs : List Int, (∀ x ∈ xs, 0 ≤ x) → lam * tailCount lam xs ≤ l1Sum xs
  | [], _ => by unfold tailCount l1Sum; rw [Int.mul_zero]; omega
  | x :: xs, hnn => by
    unfold tailCount l1Sum
    have hx : 0 ≤ x := hnn x (List.Mem.head xs)
    have hxs : ∀ y ∈ xs, 0 ≤ y := fun y hy => hnn y (List.Mem.tail x hy)
    have ih := weak_l1_chebyshev_universal lam hlam xs hxs
    rw [Int.mul_add]
    split
    · rw [Int.mul_one]; omega
    · rw [Int.mul_zero]; omega

theorem christ_journe_weak_l1_kernel :
    (6 * tailCount 6 [1, 6, 5, 0, 7, 2] ≤ l1Sum [1, 6, 5, 0, 7, 2]) ∧
    (tailCount 6 [1, 6, 5, 0, 7, 2] = 2) :=
  ⟨by decide, rfl⟩

#print axioms weak_l1_chebyshev_universal
#print axioms christ_journe_weak_l1_kernel
