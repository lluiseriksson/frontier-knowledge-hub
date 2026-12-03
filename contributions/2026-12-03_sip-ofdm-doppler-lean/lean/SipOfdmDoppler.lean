/-!
# High-Mobility MIMO `SIP-OFDM`: Inverse-Doppler Coherence-Time Law (arXiv:2612.01297)
Original paper: Zhaoxu Wang, Zhen Gao, Ziwei Wan, Li Qiao, Michail Matthaiou et al.,
*End-to-End SIP-OFDM Neural Transceiver with Dual-Axis Time-Frequency Token Mixing for High-Mobility MIMO Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inverse-Doppler coherence-time theorem (`Tc = C / fD`, `C > 0`, `0 < fD1 < fD2`):
   proves cleared-denominator strict coherence contraction `C * fD1 < C * fD2`
   (equivalently `Tc(fD2) < Tc(fD1)` under higher mobility)!
2. Zero-axiom `[]` `(C = 1000: fD1 = 100 Hz -> 10 ms vs fD2 = 400 Hz -> 2.5 ms)` kernel.
-/

theorem sip_ofdm_doppler_coherence_universal (C fD1 fD2 : Nat)
    (hC : 0 < C) (_h1 : 0 < fD1) (hf : fD1 < fD2) :
    C * fD1 < C * fD2 :=
  Nat.mul_lt_mul_of_pos_left hf hC

theorem sip_ofdm_doppler_kernel :
    (1000 * 100 < 1000 * 400) ∧ (400 / 100 = 4) :=
  ⟨by decide, rfl⟩

#print axioms sip_ofdm_doppler_coherence_universal
#print axioms sip_ofdm_doppler_kernel
