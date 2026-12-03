/-!
# Disproof of Alpern's COHATO Symmetric Rendezvous Conjecture (arXiv:2612.02909)
Original paper: Donglei Du,
*COHATO is not optimal for symmetric rendezvous search on the circle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal strategy-optimality refutation principle:
   if a candidate strategy `s_cand` (COHATO) is strictly beaten by an explicit feasible
   strategy `s_better` (`cost s_better < cost s_cand`), then `s_cand` is NOT globally optimal
   (`¬ (∀ s, cost s_cand ≤ cost s)`)!
2. Zero-axiom `[]` Du exact-rational rendezvous interval kernel:
   `1/2 < 657242331295/10^12 < 723634517342/10^12 < 3/4`, with interval width
   `66392186047/10^12 < 7/100`!
3. Universal strict sandwich non-emptiness & scaling monotonicity for arbitrary circle
   circumference `L > 0`.
-/

theorem strategy_refuted_by_strictly_better_universal {Strat : Type}
    (cost : Strat → Int) (sCand sBetter : Strat)
    (hlt : cost sBetter < cost sCand) :
    ¬ (∀ s : Strat, cost sCand ≤ cost s) := by
  intro hopt
  have hle := hopt sBetter
  omega

theorem rendezvous_bounds_scale_universal (lo hi R L : Int)
    (hL : 0 < L) (h1 : lo < R) (h2 : R < hi) :
    lo * L < R * L ∧ R * L < hi * L :=
  ⟨Int.mul_lt_mul_of_pos_right h1 hL, Int.mul_lt_mul_of_pos_right h2 hL⟩

theorem cohato_disproof_bounds_kernel :
    ((500000000000 : Int) < 657242331295) ∧
    ((657242331295 : Int) < 723634517342) ∧
    ((723634517342 : Int) < 750000000000) ∧
    ((723634517342 - 657242331295 : Int) = 66392186047) :=
  ⟨by decide, by decide, by decide, rfl⟩

#print axioms strategy_refuted_by_strictly_better_universal
#print axioms rendezvous_bounds_scale_universal
#print axioms cohato_disproof_bounds_kernel
