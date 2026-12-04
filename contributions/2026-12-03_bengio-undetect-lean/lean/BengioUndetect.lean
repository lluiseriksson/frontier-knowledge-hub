/-!
# Reward Optimization & Undetected Violations: Misalignment Incentive Equivalence (arXiv:2612.04113)
Original paper: Yoshua Bengio, Tony Metger, and Kevin Baum,
*Reward Optimization Favors Undetected Violations and Motivated Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator RL oversight-failure theorem (`D > 0`, detection prob `d / D`, penalty `P`):
   proves expected reward of a covert violation strictly beats compliant behavior
   (`D * Rs < D * Rv - d * P`) IFF expected detection penalty is smaller than illicit reward gain
   (`d * P < D * (Rv - Rs)`)!
2. Zero-axiom `[]` `(D = 100, Rs = 10, Rv = 50, P = 100: d = 10% -> 4000 > 1000 favors violation; d = 50% -> 0 < 1000 deters)` kernel.
-/

theorem rl_undetected_violation_incentive_universal (D Rs Rv d P : Int) :
    D * Rs < D * Rv - d * P ↔ d * P < D * (Rv - Rs) := by
  have hsub : D * (Rv - Rs) = D * Rv - D * Rs := Int.mul_sub D Rv Rs
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem bengio_undetect_kernel :
    ((100 * 10 : Int) < 100 * 50 - 10 * 100) ∧ ((100 * 50 - 50 * 100 : Int) < 100 * 10) :=
  ⟨by decide, by decide⟩

#print axioms rl_undetected_violation_incentive_universal
#print axioms bengio_undetect_kernel
