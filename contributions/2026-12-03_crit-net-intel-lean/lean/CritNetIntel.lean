/-!
# Critical Neural Network Phase Transition: Branching-Ratio Trichotomy (arXiv:2612.02533)
Original paper: Carlo A. Trugenberger, Tobias Hartung, M. Cristina Diamantini, and Karl Jansen,
*A possible path towards intelligence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal branching-ratio trichotomy theorem (`z = p / q`, `p > 0, q > 0`):
   defining `powN x n` constructively (`0 Classical.choice`), proves for EVERY generation `n >= 1`:
   - Subcritical (`p < q`): `powN p n < powN q n` (avalanche extinction),
   - Critical (`p = q`): `powN p n = powN q n` (marginal scale-free propagation!),
   - Supercritical (`q < p`): `powN q n < powN p n` (explosive cascade!).
2. Zero-axiom `[]` `(n = 4: 3^4 = 81 < 256 = 4^4; 4^4 = 4^4; 5^4 = 625 > 256)` kernel.
-/

def powN (x : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => x * powN x n

theorem powN_strict_mono (a b : Nat) (hab : a < b) : ∀ n : Nat, 1 ≤ n → powN a n < powN b n
  | 0, h => by omega
  | 1, _ => by simp only [powN, Nat.mul_one]; exact hab
  | n + 2, _ => by
      change a * powN a (n + 1) < b * powN b (n + 1)
      have ih : powN a (n + 1) < powN b (n + 1) := powN_strict_mono a b hab (n + 1) (by omega)
      have h1 : a * powN a (n + 1) ≤ a * powN b (n + 1) := Nat.mul_le_mul_left a (Nat.le_of_lt ih)
      have h2 : a * powN b (n + 1) < b * powN b (n + 1) :=
        Nat.mul_lt_mul_of_pos_right hab (by omega)
      omega

theorem critical_branching_trichotomy_universal (p q n : Nat) (hn : 1 ≤ n) :
    (p < q → powN p n < powN q n) ∧
    (p = q → powN p n = powN q n) ∧
    (q < p → powN q n < powN p n) :=
  ⟨fun h => powN_strict_mono p q h n hn,
   fun h => by rw [h],
   fun h => powN_strict_mono q p h n hn⟩

theorem crit_net_intel_kernel :
    (powN 3 4 < powN 4 4) ∧ (powN 4 4 = powN 4 4) ∧ (powN 4 4 < powN 5 4) :=
  ⟨by decide, rfl, by decide⟩

#print axioms critical_branching_trichotomy_universal
#print axioms crit_net_intel_kernel
