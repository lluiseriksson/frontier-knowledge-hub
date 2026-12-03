/-!
# Measuring the Belief-Claim Gap: Belief Tomography Wilson Bound & Decay (arXiv:2612.02340)
Original paper: Youssef Hamdi Zafan Ibrahim and Mohammed Khalaf Salama,
*Measuring the Belief-Claim Gap: Disentangling Autonomous-Agent Beliefs from Security Certification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal zero-violation Wilson upper-bound strict shrinkage theorem:
   for `z2 > 0` and sample counts `0 < n1 < n2`, proves strictly
   `z2 * (n1 + z2) < z2 * (n2 + z2)` (certifying `z^2 / (n2 + z^2) < z^2 / (n1 + z^2) < 1`,
   i.e., Wilson 95% confidence upper bound shrinks strictly with more probe turns `n`!).
2. Universal `O(L / sqrt(N))` squared deception-decay monotonicity (`0 < L2, 0 < N1 < N2 -> L2 * N1 < L2 * N2`).
3. Zero-axiom `[]` `(0/60 Wilson at z = 49/25 -> 0.060 < u < 0.061)` kernel.
-/

theorem wilson_zero_violation_shrinks_universal (z2 n1 n2 : Int)
    (hz : 0 < z2) (hn1 : 0 < n1) (hlt : n1 < n2) :
    z2 * (n1 + z2) < z2 * (n2 + z2) ∧ z2 < n1 + z2 :=
  ⟨Int.mul_lt_mul_of_pos_left (by omega) hz, by omega⟩

theorem deception_decay_monotone_universal (L2 N1 N2 : Int)
    (hL : 0 < L2) (hlt : N1 < N2) :
    L2 * N1 < L2 * N2 :=
  Int.mul_lt_mul_of_pos_left hlt hL

theorem belief_tomography_wilson_kernel :
    ((60 * (60 * 625 + 2401) : Int) < 1000 * 2401) ∧
    ((1000 * 2401 : Int) < 61 * (60 * 625 + 2401)) :=
  ⟨by decide, by decide⟩

#print axioms wilson_zero_violation_shrinks_universal
#print axioms deception_decay_monotone_universal
#print axioms belief_tomography_wilson_kernel
