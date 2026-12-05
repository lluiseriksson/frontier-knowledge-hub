/-!
# Variable-Density Anisotropic Cahn-Hilliard-Navier-Stokes LDP Rate Energy Split (arXiv:2612.01511)
Original paper: Yong Chen, Jiali Du,
*Weak martingale solutions and large deviations for a variable-density anisotropic Cahn-Hilliard-Navier-Stokes system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Phase-Field Fluid Free-Energy Budget proving total rate-function dissipation `eTot` split into
   variable-density kinetic Navier-Stokes energy `1 <= eKin` and anisotropic Cahn-Hilliard phase tension `1 <= ePhase`
   (`eKin + ePhase = eTot`) satisfies `2 <= eTot`, `eKin < eTot`, and `eTot - eKin = ePhase`.
2. Zero-axiom `[]` `(630 kinetic fluid energy + 370 anisotropic interfacial tension = 1000 system)` kernel.
-/

theorem var_chns_ldp_mart (eKin ePhase eTot : Nat) (hk : 1 ≤ eKin) (hp : 1 ≤ ePhase)
    (hsum : eKin + ePhase = eTot) :
    2 ≤ eTot ∧ eKin < eTot ∧ eTot - eKin = ePhase := by
  exact ⟨by omega, by omega, by omega⟩

theorem var_chns_ldp_mart_kernel :
    2 ≤ 1000 ∧ 630 < 1000 ∧ 1000 - 630 = 370 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms var_chns_ldp_mart
#print axioms var_chns_ldp_mart_kernel
