/-!
# Competing Event World Models (`CEMs`): First-Arrival Minimum-Time Law (arXiv:2612.04199)
Original paper: Yoav Wald, Xiang Gao, Sumit Chopra, Juho Lee, and Rajesh Ranganath,
*Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal competing-risks first-arrival theorem (`T_obs = min t1 t2`):
   proves `min t1 t2 ≤ t1 ∧ min t1 t2 ≤ t2`, exact winner identity `min t1 t2 = t1 ∨ min t1 t2 = t2`,
   AND if both competing events occur after `tau`, then `tau < min t1 t2`!
2. Zero-axiom `[]` `(t1 = 5, t2 = 12 -> T_obs = 5 ≤ 12; both > 3 -> 3 < 5)` kernel.
-/

theorem competing_event_first_arrival_universal (t1 t2 tau : Nat) :
    min t1 t2 ≤ t1 ∧ min t1 t2 ≤ t2 ∧
    (min t1 t2 = t1 ∨ min t1 t2 = t2) ∧
    (tau < t1 ∧ tau < t2 → tau < min t1 t2) := by
  rcases Nat.le_total t1 t2 with h | h
  · rw [Nat.min_eq_left h]
    exact ⟨by omega, h, Or.inl rfl, fun ⟨h1, _⟩ => h1⟩
  · rw [Nat.min_eq_right h]
    exact ⟨h, by omega, Or.inr rfl, fun ⟨_, h2⟩ => h2⟩

theorem competing_ev_min_kernel :
    (min 5 12 = 5) ∧ (3 < min 5 12) :=
  ⟨rfl, by decide⟩

#print axioms competing_event_first_arrival_universal
#print axioms competing_ev_min_kernel
