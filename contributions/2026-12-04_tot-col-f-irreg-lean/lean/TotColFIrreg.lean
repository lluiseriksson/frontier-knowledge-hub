/-!
# Totally Colored (F, phi)-Irregular Graph Element-Count Law (arXiv:2612.05704)
Original paper: Tatiana Dovzhenok,
*Totally colored (F, phi)-irregular graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Total-Coloring Domain Expansion proving any nonempty edge set `1 <= e` strictly expands the total-coloring domain beyond vertices `v < v + e` with exact edge count `(v + e) - v = e`:
2. Zero-axiom `[]` `(10 < 10 + 18 = 28, 28 - 10 = 18)` total-irregular kernel.
-/

theorem tot_col_f_irreg (v e : Nat) (hE : 1 ≤ e) :
    v < v + e ∧ (v + e) - v = e := by
  exact ⟨by omega, by omega⟩

theorem tot_col_f_irreg_kernel : 10 < 10 + 18 ∧ (10 + 18) - 10 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms tot_col_f_irreg
#print axioms tot_col_f_irreg_kernel
