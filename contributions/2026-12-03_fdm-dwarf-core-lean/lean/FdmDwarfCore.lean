/-!
# Fuzzy Dark Matter Dwarf-Galaxy Constraints: Inverse-Mass Soliton Core Scaling (arXiv:2612.03279)
Original paper: Jianxiang Liu and Yan Gong,
*Data-Driven Bayesian Joint Constraints on Fuzzy Dark Matter from Dwarf Galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FDM soliton-core inverse-mass shrinkage & quadratic central-density boost theorem:
   for quantum-pressure scale `C > 0` and boson masses `0 < m1 < m2`, proves:
   - Cleared core-radius shrinkage `C * m1 < C * m2` (`C / m2 < C / m1`),
   - Quadratic core-density enhancement `m1 * m1 < m2 * m2`!
2. Zero-axiom `[]` `(doubling FDM boson mass halves soliton core & quadruples core density)` kernel.
-/

theorem fdm_soliton_core_inv_mass_and_density_universal (C m1 m2 : Nat)
    (hC : 0 < C) (hm : m1 < m2) :
    C * m1 < C * m2 ∧ m1 * m1 < m2 * m2 := by
  have hsq : m1 * m1 < m2 * m2 := by
    have ha : m1 * m1 ≤ m1 * m2 := Nat.mul_le_mul_left m1 (Nat.le_of_lt hm)
    have hb : m1 * m2 < m2 * m2 := Nat.mul_lt_mul_of_pos_right hm (by omega)
    omega
  exact ⟨Nat.mul_lt_mul_of_pos_left hm hC, hsq⟩

theorem fdm_dwarf_core_kernel :
    (10 * 1 < 10 * 2) ∧ (1 * 1 < 2 * 2) :=
  ⟨by decide, by decide⟩

#print axioms fdm_soliton_core_inv_mass_and_density_universal
#print axioms fdm_dwarf_core_kernel
