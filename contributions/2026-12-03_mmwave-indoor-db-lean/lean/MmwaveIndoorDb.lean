/-!
# Indoor mmWave Synthesized Attenuation: Exact dB Link-Budget Balance Law (arXiv:2612.01394)
Original paper: Jarosław Wojtuń, Tomasz Grasza, Jan M. Kelner, Cezary Ziółkowski, Radek Zavorka et al.,
*Verification of Synthesized Attenuation Method in Indoor Environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal directional mmWave link-budget theorem (`Prx(L) = Ptx + Gtx + Grx - L`, `L1 < L2`):
   proves higher path attenuation strictly lowers received power `Prx(L2) < Prx(L1)` AND exact
   received-power drop `Prx(L1) - Prx(L2) = L2 - L1`!
2. Zero-axiom `[]` `(Ptx = 20, Gtx = Gtx = 15: L1 = 70 -> -20 dBm > -45 dBm at L2 = 95)` kernel.
-/

theorem mmwave_indoor_link_budget_universal (Ptx Gtx Grx L1 L2 : Int) (hL : L1 < L2) :
    (Ptx + Gtx + Grx - L2) < (Ptx + Gtx + Grx - L1) ∧
    (Ptx + Gtx + Grx - L1) - (Ptx + Gtx + Grx - L2) = L2 - L1 :=
  ⟨by omega, by omega⟩

theorem mmwave_indoor_db_kernel :
    ((20 + 15 + 15 - 95 : Int) < 20 + 15 + 15 - 70) ∧
    (((20 + 15 + 15 - 70 : Int) - (20 + 15 + 15 - 95)) = 95 - 70) :=
  ⟨by decide, rfl⟩

#print axioms mmwave_indoor_link_budget_universal
#print axioms mmwave_indoor_db_kernel
