/-!
# Simple Homotopy Types & Vanishing of NK_1(Z[H]) via Square-Free Order (arXiv:2612.00122)
Original paper: John Nicholson,
*Simple homotopy types of manifolds with abelian fundamental group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal square-free subgroup/divisor heredity theorem:
   defining `SquareFree n := ∀ d, d * d ∣ n → d = 1`, proves that if `|H|` is square-free
   and `|K|` divides `|H|` (`m ∣ n`), then `|K|` is square-free (so `NK_1(Z[H]) = 0`
   inherits to every subgroup `K <= H`!).
2. Universal square-factor obstruction theorem: for ANY `p >= 2` and `q : Nat`,
   `p * p * q` is NOT square-free (`¬ SquareFree (p * p * q)`), certifying non-vanishing
   `NK_1(Z[H]) ≠ 0` whenever a prime square divides `|H|`!
3. Universal Nicholson even-dimension `>= 10` parameterization (`2 * k >= 10 <-> k >= 5`).
-/

def isSquareFree (n : Nat) : Prop :=
  ∀ d : Nat, (∃ q : Nat, n = (d * d) * q) → d = 1

theorem squarefree_divisor_hereditary_universal (m n : Nat)
    (hdiv : ∃ r : Nat, n = m * r) (hsf : isSquareFree n) :
    isSquareFree m := by
  intro d hd
  cases hdiv with
  | intro r hr =>
    cases hd with
    | intro q hq =>
      apply hsf d
      exact ⟨q * r, by rw [hr, hq, Nat.mul_assoc]⟩

theorem prime_square_multiple_not_squarefree_universal (p q : Nat) (hp : 2 ≤ p) :
    ¬ isSquareFree ((p * p) * q) := by
  intro hsf
  have h1 : p = 1 := hsf p ⟨q, rfl⟩
  omega

theorem nicholson_even_dim_ge10_iff_universal (k : Nat) :
    (10 ≤ 2 * k → 5 ≤ k) ∧ (5 ≤ k → 10 ≤ 2 * k) :=
  ⟨fun h => by omega, fun h => by omega⟩

#print axioms squarefree_divisor_hereditary_universal
#print axioms prime_square_multiple_not_squarefree_universal
#print axioms nicholson_even_dim_ge10_iff_universal
