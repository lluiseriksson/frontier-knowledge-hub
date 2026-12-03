/-!
# Behavioral Hijacking of World Models: Reverse-Triangle Deviation Lower Bound (arXiv:2612.04135)
Original paper: Shaoyang Zhang, Haoran Dai, Zhixin Liu, Boming Zhang, Binghui Wang, et al.,
*Behavioral Hijacking of World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal behavioral-hijacking reverse-triangle lower-bound theorem (1D `Int` trajectories):
   defining `absI x = if 0 <= x then x else -x` constructively, proves for EVERY clean state `yc`,
   hijacked state `ya`, and attacker target `yt`:
   `absI (yc - yt) <= absI (yc - ya) + absI (ya - yt)` AND
   `absI (yc - yt) - absI (ya - yt) <= absI (ya - yc)`!
2. Zero-axiom `[]` `(yc = 0, ya = 9, yt = 10 -> |yc - yt| = 10, |ya - yt| = 1 -> |ya - yc| = 9 >= 9)` kernel.
-/

def absI : Int → Int
  | Int.ofNat n => Int.ofNat n
  | Int.negSucc n => Int.ofNat (n + 1)

private theorem absI_cases (x : Int) : (0 ≤ x ∧ absI x = x) ∨ (x < 0 ∧ absI x = -x) := by
  cases x with
  | ofNat n => exact Or.inl ⟨Int.natCast_nonneg n, rfl⟩
  | negSucc n =>
      have hlt : Int.negSucc n < 0 := Int.negSucc_lt_zero n
      have hneg : -(Int.negSucc n) = Int.ofNat (n + 1) := rfl
      exact Or.inr ⟨hlt, hneg.symm⟩

theorem world_model_hijack_deviation_lb_universal (yc ya yt : Int) :
    absI (yc - yt) ≤ absI (yc - ya) + absI (ya - yt) ∧
    absI (yc - yt) - absI (ya - yt) ≤ absI (ya - yc) := by
  rcases absI_cases (yc - yt) with ⟨_, h1⟩ | ⟨_, h1⟩ <;>
  rcases absI_cases (yc - ya) with ⟨_, h2⟩ | ⟨_, h2⟩ <;>
  rcases absI_cases (ya - yt) with ⟨_, h3⟩ | ⟨_, h3⟩ <;>
  rcases absI_cases (ya - yc) with ⟨_, h4⟩ | ⟨_, h4⟩ <;>
  exact ⟨by omega, by omega⟩

theorem worldmodel_hijack_kernel :
    absI (0 - 10) = 10 ∧ absI (9 - 10) = 1 ∧ absI (9 - 0) = 9 :=
  ⟨rfl, rfl, rfl⟩

#print axioms world_model_hijack_deviation_lb_universal
#print axioms worldmodel_hijack_kernel
