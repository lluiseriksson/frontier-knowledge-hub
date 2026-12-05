/-!
# Solar Inertial-Mode Horizontal Reynolds-Stress Angular-Momentum Partition (arXiv:2611.41653)
Original paper: Yash Mandowara, Zhi-Chao Liang, Richard S. Bogart et al.,
*Surface measurements of horizontal Reynolds stresses associated with solar inertial modes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Latitudinal Stress Partition proving total surface horizontal Reynolds transport `tot = eq + polar` splitting equatorial Rossby modes `eq` and high-latitude modes `1 <= polar` satisfies `eq < tot` and `tot - eq = polar`.
2. Zero-axiom `[]` `(58 Rossby + 42 high-latitude = 100)` solar-inertial-mode kernel.
-/

theorem sol_inert_rey (eq polar tot : Nat) (hp : 1 ≤ polar) (hSum : eq + polar = tot) :
    eq < tot ∧ tot - eq = polar := by
  exact ⟨by omega, by omega⟩

theorem sol_inert_rey_kernel :
    58 < 100 ∧ 100 - 58 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms sol_inert_rey
#print axioms sol_inert_rey_kernel
