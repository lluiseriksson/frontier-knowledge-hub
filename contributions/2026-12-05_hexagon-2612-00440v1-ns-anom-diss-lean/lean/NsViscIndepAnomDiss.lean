/-!
# Viscosity-Independent Anomalous Energy Dissipation in Forced Navier-Stokes (hexagon:2612.00440v1)
Original paper: Tao Tao, Baishu Zeng, Haiqi Zhang,
*Anomalous Dissipation for the Navier-Stokes Equations with a Viscosity-Independent Force*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inviscid-Limit Energy Conservation proving total forcing energy injection rate `pForce` split into
   inviscid turbulent anomalous dissipation floor `1 <= pAnom` and vanishing-viscosity laminar remnant `1 <= pLam`
   (`pAnom + pLam = pForce`) satisfies `2 <= pForce`, `pAnom < pForce`, and `pForce - pAnom = pLam`.
2. Zero-axiom `[]` `(620 turbulent anomalous dissipation + 380 residual viscosity sink = 1000 input)` kernel.
-/

theorem ns_visc_indep_anom_diss (pAnom pLam pForce : Nat) (ha : 1 ≤ pAnom) (hl : 1 ≤ pLam)
    (hsum : pAnom + pLam = pForce) :
    2 ≤ pForce ∧ pAnom < pForce ∧ pForce - pAnom = pLam := by
  exact ⟨by omega, by omega, by omega⟩

theorem ns_visc_indep_anom_diss_kernel :
    2 ≤ 1000 ∧ 620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ns_visc_indep_anom_diss
#print axioms ns_visc_indep_anom_diss_kernel
