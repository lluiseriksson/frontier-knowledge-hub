/-!
# InterTrojan Multi-Agent Teammate Trigger-Pair Combinatorial Growth (arXiv:2612.03110)
Original paper: Haotian Zhou,
*InterTrojan: Interaction-Aware Backdoor Attacks on Multi-Agent Vision-Language-Action Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal directed interaction-surface growth identity proving adding one teammate to an `n`-agent VLA team adds exactly `2 * n` ordered inter-agent trigger pairs (`(n + 1) * n - n * (n - 1) = 2 * n` for `n >= 1`):
2. Zero-axiom `[]` 6-agent to 7-agent InterTrojan pair kernel.
-/

theorem intertrojan_pair_growth (n : Nat) (hn : 1 ≤ n) :
    (n + 1) * n - n * (n - 1) = 2 * n := by
  have h1 : n * (n - 1) + n = n * n := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hn]
  have h2 : (n + 1) * n = n * n + n := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem intertrojan_kernel : 7 * 6 - 6 * 5 = 2 * 6 := by
  rfl

#print axioms intertrojan_pair_growth
#print axioms intertrojan_kernel
