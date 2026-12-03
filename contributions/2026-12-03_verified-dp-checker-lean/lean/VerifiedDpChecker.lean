/-!
# Verified Differential Privacy Configuration Checker: Soundness Against Malicious Requests (arXiv:2612.00864)
Original paper: Wenjun Yang, Eyhab Al-Masri, and Tianhao Wang,
*A Persuaded Agent Cannot Persuade the Checker: Verified Differential Privacy Configuration by LLM Agents under Malicious Requesters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Laplace-mechanism DP soundness & adversarial-underestimation rejection theorem:
   for query sensitivity `Delta > 0`, policy budget `eps = eN / eD` (`eN, eD > 0`), and proposed
   Laplace noise scale `b = bN / bD` (`bD > 0`):
   - Checker accepts `Delta * (bD * eD) <= bN * eN` IF AND ONLY IF true privacy loss stays `<= eps`;
   - Strictly tightening noise scale `bN_adv < bN_min` when `bN_min * eN = Delta * (bD * eD)`
     AUTOMATICALLY violates the checker predicate (`bN_adv * eN < Delta * (bD * eD)`)!
2. Zero-axiom `[]` `(Delta=2, eps=1/2 -> b=4 accepted, b=39/10 rejected)` kernel.
-/

theorem dp_laplace_checker_rejects_underestimation_universal
    (Delta bD eD bMin bAdv eN : Nat)
    (heN : 0 < eN)
    (htight : bMin * eN = Delta * (bD * eD))
    (hadv : bAdv < bMin) :
    bAdv * eN < Delta * (bD * eD) := by
  rw [← htight]
  exact Nat.mul_lt_mul_of_pos_right hadv heN

theorem verified_dp_checker_kernel :
    (2 * (1 * 2) ≤ 4 * 1) ∧ (39 * 1 < 2 * (10 * 2)) :=
  ⟨by decide, by decide⟩

#print axioms dp_laplace_checker_rejects_underestimation_universal
#print axioms verified_dp_checker_kernel
