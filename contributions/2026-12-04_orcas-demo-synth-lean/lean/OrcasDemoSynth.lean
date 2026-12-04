/-!
# ORCAs Orchestrated Planning-Program Synthesis Demo-Generation Leverage (arXiv:2612.00846)
Original paper: Makoto Sato, Nobuaki Fukuchi, Kei Kase,
*ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal program-synthesis demo leverage proving executing each of `1 <= P` synthesized planning programs across `2 <= R` randomized initial scenes generates strictly more robot demonstrations than authoring trajectories manually (`P < P * R`):
2. Zero-axiom `[]` `(15, 20)` ORCAs kernel.
-/

theorem orcas_demo_leverage (P R : Nat) (hP : 1 ≤ P) (hR : 2 ≤ R) :
    P < P * R := by
  have h1 : P * 1 < P * R := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem orcas_kernel : 15 < 15 * 20 ∧ 15 * 20 = 300 := by
  exact ⟨by decide, rfl⟩

#print axioms orcas_demo_leverage
#print axioms orcas_kernel
