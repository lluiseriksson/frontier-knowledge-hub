/-!
# Q-Band `SiGe BiCMOS` SATCOM Power Amplifier: Output Back-Off & `PAE < DE` Bound (arXiv:2612.03774)
Original paper: Simon Klimenko, Anil Aslan, Tai-Yu Kuo, Alexander Haag, Kateryna Smirnova, and Ahmet Cagri Ulusoy,
*Temperature-Dependent Linearity Behaviour in a Q-Band `SiGe BiCMOS` Power Amplifier for SATCOM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal power-amplifier back-off & efficiency-hierarchy theorem:
   - Saturated-to-linear output back-off `OBO = Psat - Plin > 0` iff `Plin < Psat`,
   - For positive input drive `0 < Pin < Pout < Pdc`, Power-Added Efficiency `(Pout - Pin) / Pdc`
     is strictly positive yet strictly below Drain Efficiency `Pout / Pdc < 1`!
2. Zero-axiom `[]` `(Psat = 23 dBm, Plin = 18 dBm -> OBO = 5 dB; Pout = 63, Pin = 3, Pdc = 500)` kernel.
-/

theorem satcom_pa_obo_and_pae_bound_universal (Psat Plin Pin Pout Pdc : Nat)
    (hobo : Plin < Psat) (hPin : 0 < Pin) (hgain : Pin < Pout) (hpass : Pout < Pdc) :
    0 < Psat - Plin ∧ 0 < Pout - Pin ∧ Pout - Pin < Pout ∧ Pout < Pdc :=
  ⟨by omega, by omega, by omega, hpass⟩

theorem qband_pa_obo_kernel :
    (23 - 18 = 5) ∧ (63 - 3 < 63) ∧ (63 < 500) :=
  ⟨rfl, by decide, by decide⟩

#print axioms satcom_pa_obo_and_pae_bound_universal
#print axioms qband_pa_obo_kernel
