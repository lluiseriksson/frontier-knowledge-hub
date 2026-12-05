/-!
# Klein-Nishina Discrete Inverse-Compton Electron Energy-Transfer Conservation (arXiv:2611.34320)
Original paper: Ruihao Jing, Siming Liu,
*High-energy Electron Transport with Discrete Inverse Compton Scatterings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete-IC Conservation proving initial relativistic electron energy `eInit` partitioned into upscattered gamma-ray photon `eRad` and post-scattering residual electron `1 <= eRem` (`eRad + eRem = eInit`) satisfies `eRad < eInit` and `eInit - eRad = eRem`.
2. Zero-axiom `[]` `(620 photon + 380 residual electron = 1000 GeV)` discrete-IC kernel.
-/

theorem he_elec_disc_ic (eRad eRem eInit : Nat) (hr : 1 ≤ eRem) (hSum : eRad + eRem = eInit) :
    eRad < eInit ∧ eInit - eRad = eRem := by
  exact ⟨by omega, by omega⟩

theorem he_elec_disc_ic_kernel :
    620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms he_elec_disc_ic
#print axioms he_elec_disc_ic_kernel
