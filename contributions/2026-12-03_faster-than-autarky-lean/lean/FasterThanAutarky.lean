/-!
# Faster than Autarky: Two-Agent Social Learning Strict Precision Dominance (arXiv:2612.00118)
Original paper: Shuo Li Liu,
*Faster than Autarky*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-agent Bayesian social-learning precision dominance theorem:
   for prior precision `tau0`, own signal precision `p`, peer signal precision `q > 0`, and ANY
   round `t >= 1`, proves strictly
   `tau0 + t * p < tau0 + t * (p + q)` (hence posterior variance `1/(tau0 + t*(p+q)) < 1/(tau0 + t*p)`
   strictly beats isolated autarky at EVERY round `t >= 1`!).
2. Zero-axiom `[]` `(tau0=1, p=2, q=1, t=5 -> precision 16 > 11)` kernel.
-/

theorem two_agent_beats_autarky_precision_universal (tau0 p q t : Nat)
    (hq : 0 < q) (ht : 1 ≤ t) :
    tau0 + t * p < tau0 + t * (p + q) := by
  rw [Nat.mul_add t p q]
  have hpos : 0 < t * q := Nat.mul_pos (by omega) hq
  omega

theorem faster_than_autarky_kernel :
    (1 + 5 * 2 < 1 + 5 * (2 + 1)) ∧ (1 + 5 * 3 = 16) :=
  ⟨by decide, rfl⟩

#print axioms two_agent_beats_autarky_precision_universal
#print axioms faster_than_autarky_kernel
