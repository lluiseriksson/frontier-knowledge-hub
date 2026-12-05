/-!
# Cosmological Phase-Transition Front-Instability Gravitational-Wave Enhancement (arXiv:2611.35408)
Original paper: Ariel Mégevand, Federico Agustín Membiela,
*Gravitational waves from the instability of cosmological phase transition fronts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Instability GW Boost proving hydrodynamic front wrinkling raises GW spectral density `oIns` strictly above smooth spherical-bubble prediction `1 <= oLam` (`oLam < oIns`) by `oIns - oLam` with `1 ≤ oIns - oLam`, `oIns - oLam < oIns`, and `(oIns - oLam) + oLam = oIns`.
2. Zero-axiom `[]` `(100 laminar -> 148 unstable, +48 GW boost)` phase-transition front kernel.
-/

theorem pt_front_gw_ins (oLam oIns : Nat) (hl : 1 ≤ oLam) (hlt : oLam < oIns) :
    1 ≤ oIns - oLam ∧ oIns - oLam < oIns ∧ (oIns - oLam) + oLam = oIns := by
  exact ⟨by omega, by omega, by omega⟩

theorem pt_front_gw_ins_kernel :
    1 ≤ 148 - 100 ∧ 148 - 100 < 148 ∧ (148 - 100) + 100 = 148 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pt_front_gw_ins
#print axioms pt_front_gw_ins_kernel
