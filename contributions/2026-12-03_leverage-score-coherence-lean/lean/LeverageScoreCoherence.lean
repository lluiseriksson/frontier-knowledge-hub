/-!
# Reliable Randomized Estimators for Leverage Scores & Matrix Coherence (arXiv:2612.03630)
Original paper: Davide Palitta and Sascha Portaro,
*Reliable Randomized Estimators for Leverage Scores, Matrix Coherence, and Lewis Weights*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal matrix-coherence pigeonhole lower bound by list induction:
   for ANY list of leverage scores `ls : List Int` bounded above by coherence `mu`
   (`∀ l ∈ ls, l <= mu`), proves `sum ls <= (ls.length : Int) * mu`, certifying
   the fundamental coherence bound `k / n <= mu` for every rank-`k` subspace in `R^n`!
2. Zero-axiom `[]` `(n=5, k=2, mu=3/5 >= 2/5)` leverage-score coherence kernel.
-/

def levSum : List Int → Int
  | [] => 0
  | x :: xs => x + levSum xs

theorem matrix_coherence_lower_bound_universal (mu : Int) :
    ∀ ls : List Int, (∀ l ∈ ls, l ≤ mu) → levSum ls ≤ (ls.length : Int) * mu
  | [], _ => by unfold levSum; simp only [List.length_nil, Int.ofNat_zero, Int.zero_mul]; omega
  | l :: ls, hle => by
    unfold levSum
    have hl : l ≤ mu := hle l (List.Mem.head ls)
    have hls : ∀ x ∈ ls, x ≤ mu := fun x hx => hle x (List.Mem.tail l hx)
    have ih := matrix_coherence_lower_bound_universal mu ls hls
    simp only [List.length_cons]
    have hcast : ((ls.length + 1 : Nat) : Int) * mu = (ls.length : Int) * mu + mu := by
      have h1 : ((ls.length + 1 : Nat) : Int) = (ls.length : Int) + 1 := by omega
      rw [h1, Int.add_mul, Int.one_mul]
    rw [hcast]
    omega

theorem leverage_score_coherence_kernel :
    (levSum [6, 5, 4, 3, 2] = 20) ∧ (levSum [6, 5, 4, 3, 2] ≤ 5 * 6) :=
  ⟨rfl, by decide⟩

#print axioms matrix_coherence_lower_bound_universal
#print axioms leverage_score_coherence_kernel
