/-!
# `EgoCo` Dual-Humanoid Collaborative Carrying: Minimax Load-Sharing Optimality (arXiv:2612.04361)
Original paper: Qixin Xiao, Zhengjie Xu, Ye Li, Haochen Liu, and Stella X. Yu,
*EgoCo: From Egocentric Perception to Object-Centric Collaborative Carrying*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-humanoid minimax load-sharing theorem (`f1 + f2 = 2 * h`):
   proves peak individual carrier load always satisfies `h ≤ max f1 f2`, with minimum peak load
   attained (`max f1 f2 = h`) IFF load is balanced (`f1 = h ∧ f2 = h`)!
2. Zero-axiom `[]` `(2 * h = 100 N: equal 50/50 -> max = 50 < 75 at 75/25 split)` kernel.
-/

theorem egoco_dual_humanoid_load_minimax_universal (f1 f2 h : Nat)
    (hsum : f1 + f2 = 2 * h) :
    h ≤ max f1 f2 ∧ (max f1 f2 = h ↔ f1 = h ∧ f2 = h) := by
  rcases Nat.le_total f1 f2 with h12 | h21
  · have hm : max f1 f2 = f2 := Nat.max_eq_right h12
    rw [hm]
    exact ⟨by omega, ⟨fun hf => ⟨by omega, hf⟩, fun ⟨_, hf⟩ => hf⟩⟩
  · have hm : max f1 f2 = f1 := Nat.max_eq_left h21
    rw [hm]
    exact ⟨by omega, ⟨fun hf => ⟨hf, by omega⟩, fun ⟨hf, _⟩ => hf⟩⟩

theorem egoco_load_share_kernel :
    (max 50 50 = 50) ∧ (50 < max 75 25) :=
  ⟨rfl, by decide⟩

#print axioms egoco_dual_humanoid_load_minimax_universal
#print axioms egoco_load_share_kernel
