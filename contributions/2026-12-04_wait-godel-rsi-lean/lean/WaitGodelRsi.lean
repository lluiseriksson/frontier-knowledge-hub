/-!
# Waiting-for-Godel Second-Order Meta-RSI Discrete-Convexity Equivalence (arXiv:2612.06167)
Original paper: Anja Surina, Thomas Foster, Louis Kirsch, Edward Hughes,
*Waiting for Gödel: Do Self-Improving Agents Improve at Improving?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Second-Order Acceleration Equivalence proving for a non-decreasing improvement trajectory `s0 <= s1 <= s2`, accelerating gain per step (`s1 - s0 < s2 - s1`) holds if and only if strict discrete convexity `2 * s1 < s0 + s2` holds:
2. Zero-axiom `[]` `(10 -> 16 -> 28: gain 6 < 12, 2*16 = 32 < 38 = 10 + 28)` Godel-RSI kernel.
-/

theorem wait_godel_rsi (s0 s1 s2 : Nat) (h1 : s0 ≤ s1) (h2 : s1 ≤ s2) :
    (s1 - s0 < s2 - s1) ↔ (2 * s1 < s0 + s2) := by
  constructor <;> intro h <;> omega

theorem wait_godel_rsi_kernel : 16 - 10 < 28 - 16 ∧ 2 * 16 < 10 + 28 := by
  exact ⟨by decide, by decide⟩

#print axioms wait_godel_rsi
#print axioms wait_godel_rsi_kernel
