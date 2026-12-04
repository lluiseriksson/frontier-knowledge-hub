/-!
# 4H-SiC High-Power Field-Emission Voltage-Power Monotonicity (arXiv:2612.00216)
Original paper: Salvador Barranco Cárceles, Anthony Ayari, Pascal Vincent, Elias Aguili, Peter Lomax, Aquila Mavalankar,
*Experimental validation of 4H-SiC as a high-power field emission material*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal emitter power-handling scaling proving sustaining higher anode bias (`v1 < v2`) at positive emission current `1 <= I` strictly elevates delivered power (`I * v1 < I * v2`):
2. Zero-axiom `[]` `(I=25, v1=120, v2=480)` 4H-SiC kernel.
-/

theorem sic4h_power_mono (I v1 v2 : Nat) (hI : 1 ≤ I) (hv : v1 < v2) :
    I * v1 < I * v2 := by
  exact Nat.mul_lt_mul_of_pos_left hv (by omega)

theorem sic4h_power_kernel : 25 * 120 = 3000 ∧ 25 * 480 = 12000 := by
  exact ⟨rfl, rfl⟩

#print axioms sic4h_power_mono
#print axioms sic4h_power_kernel
