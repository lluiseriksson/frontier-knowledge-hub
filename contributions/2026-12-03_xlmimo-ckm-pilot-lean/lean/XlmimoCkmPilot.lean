/-!
# Near-Field XL-MIMO `ISAC` Channel Knowledge Maps: Pilot-Reduction Payload Gain (arXiv:2612.03492)
Original paper: Yuan Guo, Siyao Zhang, Yilong Chen, Zixiang Ren, Xianghao Yu, and Derrick Wing Kwan Ng,
*Environment-Aware Near-Field Channel Estimation in XL-MIMO ISAC Systems: Exploiting Channel Knowledge Maps and Wireless Sensing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CKM-assisted pilot-overhead reduction theorem (`Tckm < Tfull < Tcoh`):
   proves strictly more payload symbols `Tcoh - Tfull < Tcoh - Tckm` AND exact recovered throughput
   slots `(Tcoh - Tckm) - (Tcoh - Tfull) = Tfull - Tckm`!
2. Zero-axiom `[]` `(Tcoh = 256: Tfull = 96 -> 160 data vs Tckm = 16 -> 240 data, +80 symbols)` kernel.
-/

theorem xlmimo_ckm_pilot_gain_universal (Tckm Tfull Tcoh : Nat)
    (hcut : Tckm < Tfull) (hcoh : Tfull < Tcoh) :
    Tcoh - Tfull < Tcoh - Tckm ∧
    (Tcoh - Tckm) - (Tcoh - Tfull) = Tfull - Tckm :=
  ⟨by omega, by omega⟩

theorem xlmimo_ckm_pilot_kernel :
    (256 - 96 < 256 - 16) ∧ ((256 - 16) - (256 - 96) = 96 - 16) :=
  ⟨by decide, rfl⟩

#print axioms xlmimo_ckm_pilot_gain_universal
#print axioms xlmimo_ckm_pilot_kernel
