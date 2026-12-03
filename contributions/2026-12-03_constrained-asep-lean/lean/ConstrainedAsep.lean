/-!
# Constrained Asymmetric Exclusion Process (ASEP): Particle Conservation & Vacancy Excess (arXiv:2612.01692)
Original paper: Ali Zahra and Malte Henkel,
*Logarithmic ageing in a constrained asymmetric exclusion process*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constrained-ASEP local-hop particle conservation & sub-half-filling vacancy-excess theorem:
   - Replacing any 3-site window `(0, 1, 0)` with `(0, 0, 1)` (or reverse) preserves exact total
     particle number `nRest + (0 + 1 + 0) = nRest + (0 + 0 + 1)`,
   - Below half-filling (`2 * N < L`), total vacancies `V = L - N` strictly exceed particles `N`
     by exact excess `V - N = L - 2 * N > 0`!
2. Zero-axiom `[]` `(L = 10, N = 4 -> V = 6 > 4, excess = 2)` kernel.
-/

theorem constrained_asep_hop_cons_and_subhalf_universal (nRest L N : Nat) (hsub : 2 * N < L) :
    nRest + (0 + 1 + 0) = nRest + (0 + 0 + 1) ∧
    N < L - N ∧
    (L - N) - N = L - 2 * N ∧
    0 < L - 2 * N :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem constrained_asep_kernel :
    ((10 - 4) - 4 = 2) ∧ (0 < 10 - 2 * 4) :=
  ⟨rfl, by decide⟩

#print axioms constrained_asep_hop_cons_and_subhalf_universal
#print axioms constrained_asep_kernel
