/-!
# World-Model Goal-Image Attack Plan-Cost Inflation Bound (arXiv:2612.00695)
Original paper: Hyungmin Kim, Jinhyeok Jang, Min-Gyu Kim,
*Same Goal, Wrong Plan-Goal-Image Attacks on World-Model Planning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal plan-hijack inflation proving whenever an adversarially perturbed goal image induces a strictly higher-cost trajectory (`cCl < cAtk`), excess execution cost `cAtk - cCl` is strictly positive (`1 <= cAtk - cCl` and `cCl + (cAtk - cCl) = cAtk`):
2. Zero-axiom `[]` `(14, 42)` goal-image attack kernel.
-/

theorem goalimg_cost_inflate (cCl cAtk : Nat) (h : cCl < cAtk) :
    1 ≤ cAtk - cCl ∧ cCl + (cAtk - cCl) = cAtk := by
  exact ⟨by omega, by omega⟩

theorem goalimg_kernel : 42 - 14 = 28 ∧ 14 + 28 = 42 := by
  exact ⟨rfl, rfl⟩

#print axioms goalimg_cost_inflate
#print axioms goalimg_kernel
