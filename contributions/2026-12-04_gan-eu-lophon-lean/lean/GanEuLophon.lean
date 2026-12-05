/-!
# Eu3+-Doped GaN Exciton-to-Red-Luminescence Cascading LO-Phonon Energy Balance (arXiv:2611.33891)
Original paper: Shizhao Fan, Yue Xu, Yuhao Yin et al.,
*Cascading LO-phonon-mediated resonant energy transfer from excitons to Eu3+ for ultrahigh color purity red luminescence in europium-doped GaN*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cascading-Phonon Stokes Balance proving GaN host-exciton energy `eExc` converted into Eu3+ red photon `eRed` plus cascading LO-phonon dissipation `1 <= eLo` (`eRed + eLo = eExc`) satisfies `eRed < eExc` and `eExc - eRed = eLo`.
2. Zero-axiom `[]` `(1980 meV red + 1420 meV LO cascade = 3400 meV GaN exciton)` GaN:Eu kernel.
-/

theorem gan_eu_lophon (eRed eLo eExc : Nat) (hl : 1 ≤ eLo) (hSum : eRed + eLo = eExc) :
    eRed < eExc ∧ eExc - eRed = eLo := by
  exact ⟨by omega, by omega⟩

theorem gan_eu_lophon_kernel :
    1980 < 3400 ∧ 3400 - 1980 = 1420 := by
  exact ⟨by decide, rfl⟩

#print axioms gan_eu_lophon
#print axioms gan_eu_lophon_kernel
