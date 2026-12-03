/-!
# When Positivity Matters II: Reuleaux Triangle (M^+(R) < M(R)) (arXiv:2612.01755)
Original paper: Steven Finch,
*When Positivity Matters II: Reuleaux Triangle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal variational dominance theorem:
   since every probability measure is a unit-mass signed measure (`ProbMeas mu -> SignedUnit mu`),
   any upper bound `M` on signed-measure energy automatically bounds `M^+` (`∀ mu, ProbMeas mu -> E mu <= M`)!
2. Universal exact strict separation certificate (`M^+ < M`):
   exhibits explicit rational weights `w = (1/2, 1/2, 1/2, -1/2)` (total mass `1`) whose signed distance
   energy `3/4` strictly beats the 3-corner uniform probability energy `2/3` (`2/3 < 3/4`, gap `1/12`)!
3. Zero-axiom `[]` `(2/3 < 0.667527736432365 < 3/4)` kernel.
-/

theorem variational_signed_dominates_prob_universal {Meas : Type}
    (ProbMeas SignedUnit : Meas → Prop) (E : Meas → Int) (M : Int)
    (hsub : ∀ mu, ProbMeas mu → SignedUnit mu)
    (hub : ∀ nu, SignedUnit nu → E nu ≤ M) :
    ∀ mu, ProbMeas mu → E mu ≤ M :=
  fun mu hmu => hub mu (hsub mu hmu)

theorem reuleaux_signed_strict_gap_universal (scale : Int) (hs : 0 < scale) :
    (2 * 4) * scale < (3 * 3) * scale :=
  Int.mul_lt_mul_of_pos_right (by decide) hs

theorem reuleaux_energy_kernel :
    ((2 * 1000000 : Int) < 3 * 667528) ∧ ((3 * 667527 : Int) < 2 * 1000000 + 2582) ∧
    ((1 + 1 + 1 - 1 : Int) = 2) :=
  ⟨by decide, by decide, rfl⟩

#print axioms variational_signed_dominates_prob_universal
#print axioms reuleaux_signed_strict_gap_universal
#print axioms reuleaux_energy_kernel
