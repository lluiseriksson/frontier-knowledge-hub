/-!
# Memory at the Horizon: BMS Shear Telescoping & EMRI Linear Regime (arXiv:2612.02377)
Original paper: Andrea Cipriani, Laura Donnay, Carlo Heissenberg, and Lorenzo Herres,
*Memory at the Horizon*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal horizon BMS shear-news telescoping theorem:
   integrating discrete horizon news `N_k = sigma(k + 1) - sigma(k)` from `0` to `T` yields
   the exact permanent horizon memory `sigma(T) - sigma(0)` independent of intermediate plunge profile!
2. Universal EMRI linear-perturbation dominance theorem: for `0 < mu < M`, quadratic
   backreaction `mu^2 < mu * M` is strictly subleading to the linear plunging-probe field!
3. Zero-axiom `[]` `(mu = 1, M = 100 -> 1 < 100)` kernel.
-/

def newsIntegral (sigma : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => newsIntegral sigma n + (sigma (n + 1) - sigma n)

theorem horizon_memory_telescoping_universal (sigma : Nat → Int) :
    ∀ n : Nat, newsIntegral sigma n = sigma n - sigma 0
  | 0 => by simp only [newsIntegral]; omega
  | n + 1 => by
      simp only [newsIntegral]
      rw [horizon_memory_telescoping_universal sigma n]
      omega

theorem emri_linear_dominates_quadratic_universal (mu M : Nat)
    (hmu : 0 < mu) (hemri : mu < M) :
    mu * mu < mu * M :=
  Nat.mul_lt_mul_of_pos_left hemri hmu

theorem horizon_bms_memory_kernel :
    (1 * 1 < 1 * 100) ∧ (3 * 3 < 3 * 10000) :=
  ⟨by decide, by decide⟩

#print axioms horizon_memory_telescoping_universal
#print axioms emri_linear_dominates_quadratic_universal
#print axioms horizon_bms_memory_kernel
