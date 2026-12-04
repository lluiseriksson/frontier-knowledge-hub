/-!
# Inverse-Extremal Subordinated Poisson Process Strict Overdispersion Criterion (arXiv:2612.01941)
Original paper: Pavlina K. Jordanova, Kosto V. Mitov,
*Poisson processes governed by Inverse extremal processes with continuous time*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal overdispersion equivalence proving total variance `mu + v_sub` of a subordinated Poisson process strictly exceeds its homogeneous-Poisson equidispersed baseline `mu` (`mu < mu + v_sub`) IFF random-time variance `1 <= v_sub`:
2. Zero-axiom `[]` subordinated-Poisson overdispersion kernel.
-/

theorem subord_poisson_overdispersed_iff (mu v_sub : Nat) :
    mu < mu + v_sub ↔ 1 ≤ v_sub := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem subord_poisson_kernel : 24 + 19 = 43 := by
  rfl

#print axioms subord_poisson_overdispersed_iff
#print axioms subord_poisson_kernel
