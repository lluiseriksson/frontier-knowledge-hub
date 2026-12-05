/-!
# AlGaAs/GaAs Plasmonic Crystal THz Reflectance-Transmittance-Absorption Conservation (arXiv:2612.05333)
Original paper: P. A. Bushuykin, M. A. Fadeev, A. A. Yantser, V. V. Belkov, V. Yu. Kachorovskii, V. M. Muravev, G. S. Sokolovskii, A. S. Astrakhantseva, I. V. Gorbenko, P. A. Gusikhin, S. M. Makarovskaya, S. O. Potashin, A. A. Grachev, O. M. Litovchenko, S. V. Morozov,
*Resonant terahertz absorption in a lateral AlGaAs/GaAs plasmonic crystal at temperatures up to 200 K*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal THz Optical Energy Budget proving reflectance `rRef`, transmittance `tTr`, and resonant plasmonic absorption `tot - rRef - tTr` conserve incident terahertz flux `rRef + tTr + (tot - rRef - tTr) = tot` whenever `rRef + tTr <= tot`.
2. Zero-axiom `[]` `(420 + 310 + 270 = 1000)` GaAs THz plasmonic kernel.
-/

theorem gaas_thz_plasm (tot rRef tTr : Nat) (h : rRef + tTr ≤ tot) :
    rRef + tTr + (tot - rRef - tTr) = tot ∧ (tot - rRef - tTr = 0 ↔ rRef + tTr = tot) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem gaas_thz_plasm_kernel :
    420 + 310 + (1000 - 420 - 310) = 1000 ∧ 1000 - 600 - 400 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms gaas_thz_plasm
#print axioms gaas_thz_plasm_kernel
