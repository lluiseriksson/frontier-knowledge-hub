/-!
# Ruddlesden-Popper Halide Perovskite Charge-Neutrality Stoichiometry Identity (arXiv:2612.05615)
Original paper: Raja Sekhar Muddam, Qingping Wang, Tom Greig, Julia L. Payne, Steve Beeby, Matthew S. Dyer, Chris Bowen, Lethy Krishnan Jagadamma,
*Tunable Ferroelectric Properties in Ruddlesden-Popper BuA2FAn-1PbnBr3n+1 Halide Perovskite Thin Films for Next-Generation Piezoelectric Energy Harvesting Devices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ruddlesden-Popper Stoichiometric Valence Balance proving for every layer index `1 <= n`, cation valence sum `2 * 1 + (n - 1) * 1 + n * 2` (`BuA2 + FA_(n-1) + Pb_n`) equals exact bromide anion valence `3 * n + 1` (`Br_(3n+1)`).
2. Zero-axiom `[]` `(n = 3 -> 2 + 2 + 6 = 10)` Ruddlesden-Popper perovskite kernel.
-/

theorem rp_perov_piezo (n : Nat) (h : 1 ≤ n) :
    2 + (n - 1) + 2 * n = 3 * n + 1 ∧ 4 ≤ 3 * n + 1 := by
  exact ⟨by omega, by omega⟩

theorem rp_perov_piezo_kernel :
    2 + (3 - 1) + 2 * 3 = 3 * 3 + 1 ∧ 4 ≤ 3 * 3 + 1 := by
  exact ⟨rfl, by decide⟩

#print axioms rp_perov_piezo
#print axioms rp_perov_piezo_kernel
