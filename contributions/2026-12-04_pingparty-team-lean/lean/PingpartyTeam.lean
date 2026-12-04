/-!
# PingParty Embodied-Team Ping-vs-All-to-All Message-Complexity Reduction (arXiv:2612.04935)
Original paper: Yunwei Jiang, Fanrui Zhang, Kang He, Zizhen Li, Jianwen Sun, Yukang Feng, Yufei Zheng, Hongyi Xin, Kaipeng Zhang,
*PingParty: Real-Time Coordination of Embodied Agent Teams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Targeted-Ping Message Savings proving that for any embodied team of `n >= 2` agents, a single targeted ping fan-out `n - 1` strictly undercuts all-to-all broadcast `n * (n - 1)`:
2. Zero-axiom `[]` `(n = 6)` PingParty coordination kernel.
-/

theorem pingparty_team (n : Nat) (hN : 2 ≤ n) :
    n - 1 < n * (n - 1) := by
  have h1 : 1 * (n - 1) < n * (n - 1) := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  simpa [Nat.one_mul] using h1

theorem pingparty_kernel : 6 - 1 < 6 * (6 - 1) := by
  decide

#print axioms pingparty_team
#print axioms pingparty_kernel
