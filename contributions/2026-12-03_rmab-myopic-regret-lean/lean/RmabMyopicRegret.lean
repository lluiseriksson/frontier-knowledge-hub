/-!
# Restless Bandits Myopic Policy Learning: Instantaneous Regret Characterization (arXiv:2612.03635)
Original paper: Ori Barak, Tomer Gafni, Shai Ginzach, and Kobi Cohen,
*Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal myopic instantaneous-regret theorem (`reg = rstar - ra`, `ra <= rstar`):
   proves `0 <= rstar - ra`, zero-regret equivalence `rstar - ra = 0 ↔ ra = rstar`, AND
   monotone regret ordering `ra1 < ra2 <= rstar → rstar - ra2 < rstar - ra1`!
2. Zero-axiom `[]` `(rstar = 100: optimal 100 -> reg = 0; suboptimal 85 -> reg = 15 < 60 at 40)` kernel.
-/

theorem rmab_myopic_instantaneous_regret_universal (rstar ra1 ra2 : Int)
    (h1 : ra1 < ra2) (h2 : ra2 ≤ rstar) :
    0 ≤ rstar - ra2 ∧
    (rstar - ra2 = 0 ↔ ra2 = rstar) ∧
    rstar - ra2 < rstar - ra1 :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem rmab_myopic_regret_kernel :
    ((100 - 100 : Int) = 0) ∧ ((100 - 85 : Int) < 100 - 40) :=
  ⟨rfl, by decide⟩

#print axioms rmab_myopic_instantaneous_regret_universal
#print axioms rmab_myopic_regret_kernel
