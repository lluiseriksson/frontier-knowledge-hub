/-!
# `SuperCDMS HVeV` Cryogenic TES Detector: Neganov-Trofimov-Luke Phonon Gain Law (arXiv:2612.00299)
Original paper: Hope Fu, Aditi Pradeep, Aviv Simchony, Qihua Wang, Caitlyn Stone-Whitehead, and James L. Ryan,
*Position-Dependent response of a SuperCDMS HVeV detector using a MEMS-based calibration system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NTL phonon-amplification theorem (`E_ph(V) = Erec + Neh * V`, `Neh > 0`, `V1 < V2`):
   proves raising HV bias strictly amplifies total TES phonon signal `Erec + Neh * V1 < Erec + Neh * V2`
   AND exact gain increment `(Erec + Neh * V2) - (Erec + Neh * V1) = Neh * (V2 - V1)`!
2. Zero-axiom `[]` `(Erec = 10 eV, Neh = 5: V = 0 V -> 10 eV vs V = 100 V -> 510 eV, +500 eV NTL gain)` kernel.
-/

theorem supercdms_ntl_phonon_gain_universal (Erec Neh V1 V2 : Nat)
    (hN : 0 < Neh) (hV : V1 < V2) :
    Erec + Neh * V1 < Erec + Neh * V2 ∧
    (Erec + Neh * V2) - (Erec + Neh * V1) = Neh * (V2 - V1) := by
  have hlt : Neh * V1 < Neh * V2 := Nat.mul_lt_mul_of_pos_left hV hN
  have hsub : Neh * V2 - Neh * V1 = Neh * (V2 - V1) := (Nat.mul_sub_left_distrib Neh V2 V1).symm
  exact ⟨by omega, by omega⟩

theorem supercdms_ntl_kernel :
    (10 + 5 * 0 < 10 + 5 * 100) ∧ ((10 + 5 * 100) - (10 + 5 * 0) = 5 * (100 - 0)) :=
  ⟨by decide, rfl⟩

#print axioms supercdms_ntl_phonon_gain_universal
#print axioms supercdms_ntl_kernel
