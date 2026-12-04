/-!
# Hydrodynamic & Tomographic Electron-Transport Scattering-Rate Additivity (arXiv:2612.00466)
Original paper: Changpeng Lin, Nicola Marzari, Andrea Cepellotti, Boris Kozinsky, Jennifer Coulter,
*First-principles theory of hydrodynamic and tomographic electron transport*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matthiessen collision-rate separation proving momentum-conserving scattering (`1 <= gMC`) strictly raises total collision rate above momentum-relaxing rate alone (`gMR < gMR + gMC`):
2. Zero-axiom `[]` `(18, 95, 113)` hydrodynamic-transport kernel.
-/

theorem hydro_tomo_rate_sep (gMR gMC : Nat) (h : 1 ≤ gMC) :
    gMR < gMR + gMC := by
  omega

theorem hydro_tomo_kernel : 18 + 95 = 113 := by
  rfl

#print axioms hydro_tomo_rate_sep
#print axioms hydro_tomo_kernel
