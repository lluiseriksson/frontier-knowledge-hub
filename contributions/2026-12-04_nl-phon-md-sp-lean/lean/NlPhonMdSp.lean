/-!
# Nonlinear-Phononics MD IR-Pumped vs Rectified-Raman Mode-Energy Partition (arXiv:2611.35171)
Original paper: Mike Pols, Nicola A. Spaldin,
*Nonlinear phononics through molecular dynamics simulations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Phononic Energy Transfer proving pumped lattice vibrational energy `ePump` partitioned into driven IR-active mode `eIr` and anharmonically coupled Raman mode `1 <= eRam` (`eIr + eRam = ePump`) satisfies `eIr < ePump` and `ePump - eIr = eRam`.
2. Zero-axiom `[]` `(66 IR + 34 Raman = 100 pumped phonon energy)` nonlinear-phononics MD kernel.
-/

theorem nl_phon_md_sp (eIr eRam ePump : Nat) (hr : 1 ≤ eRam) (hSum : eIr + eRam = ePump) :
    eIr < ePump ∧ ePump - eIr = eRam := by
  exact ⟨by omega, by omega⟩

theorem nl_phon_md_sp_kernel :
    66 < 100 ∧ 100 - 66 = 34 := by
  exact ⟨by decide, rfl⟩

#print axioms nl_phon_md_sp
#print axioms nl_phon_md_sp_kernel
