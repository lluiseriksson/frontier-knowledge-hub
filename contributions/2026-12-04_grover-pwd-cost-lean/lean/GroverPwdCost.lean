/-!
# Grover Password-Cracking Per-Guess Overhead Crossing Threshold (arXiv:2612.06234)
Original paper: Cillian Vickers-Hayes, Hannah McAleese, Hazel Murray,
*Fewer Guesses, Expensive Guesses: The Practical Impact of Grover's Algorithm on Password Cracking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Grover Practical-Advantage Threshold proving for search space `N = s * s` (`1 <= s`), whenever quantum per-oracle cost `cQ` exceeds `s * cCl`, Grover total work `s * cQ` strictly exceeds classical brute force `(s * s) * cCl`:
2. Zero-axiom `[]` `(s = 1000, cCl = 1, cQ = 2000 -> 2*10^6 > 10^6)` Grover-cost kernel.
-/

theorem grover_pwd_cost (s cCl cQ : Nat) (hS : 1 ≤ s) (hOver : s * cCl < cQ) :
    (s * s) * cCl < s * cQ := by
  have h1 : s * (s * cCl) < s * cQ := Nat.mul_lt_mul_of_pos_left hOver (by omega)
  rw [← Nat.mul_assoc] at h1
  exact h1

theorem grover_pwd_cost_kernel : (1000 * 1000) * 1 < 1000 * 2000 := by
  decide

#print axioms grover_pwd_cost
#print axioms grover_pwd_cost_kernel
