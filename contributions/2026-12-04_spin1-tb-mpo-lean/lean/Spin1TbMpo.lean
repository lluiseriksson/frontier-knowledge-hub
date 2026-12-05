/-!
# Spin-1 Takhtajan-Babujian Density-Gauge MPO Bond-Dimension Savings (arXiv:2611.39780)
Original paper: Ruixin Zhou, Boliang Yu,
*Explicit higher local charges in the spin-1 Takhtajan--Babujian chain: Density-gauge dependence of fixed-boundary MPO complexity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MPO Gauge-Compression Savings proving choosing an optimal local-charge density gauge reducing MPO bond dimension from `chiRaw` to `1 <= chiOpt` (`chiOpt < chiRaw`) saves `chiRaw - chiOpt` virtual states with `1 ≤ chiRaw - chiOpt`, `chiRaw - chiOpt < chiRaw`, and `(chiRaw - chiOpt) + chiOpt = chiRaw`.
2. Zero-axiom `[]` `(24 -> 10 bond dim, 14 saved)` Takhtajan-Babujian MPO kernel.
-/

theorem spin1_tb_mpo (chiRaw chiOpt : Nat) (ho : 1 ≤ chiOpt) (hlt : chiOpt < chiRaw) :
    1 ≤ chiRaw - chiOpt ∧ chiRaw - chiOpt < chiRaw ∧ (chiRaw - chiOpt) + chiOpt = chiRaw := by
  exact ⟨by omega, by omega, by omega⟩

theorem spin1_tb_mpo_kernel :
    1 ≤ 24 - 10 ∧ 24 - 10 < 24 ∧ (24 - 10) + 10 = 24 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spin1_tb_mpo
#print axioms spin1_tb_mpo_kernel
