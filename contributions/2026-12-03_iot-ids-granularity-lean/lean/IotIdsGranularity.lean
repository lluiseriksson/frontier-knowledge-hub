/-!
# Energy-Aware IoT Gateway Intrusion Detection: Battery-Lifetime Granularity Tradeoff (arXiv:2612.02529)
Original paper: Huixue Han, Shangzhi Xu, Tao Liu, Yu-Chu Tian, and Chunjie Zhou,
*Energy-Aware Intrusion Detection Granularity for IoT Gateways*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IoT battery-budget packet-capacity ordering theorem:
   for battery energy `B > 0` and per-packet inference energies `0 < eBin < eFam < eFine`,
   proves that any fine-grained packet count `Nfine` fitting inside `B` (`Nfine * eFine <= B`)
   leaves strictly positive energy surplus `0 < B - Nfine * eBin` at binary granularity!
2. Zero-axiom `[]` `(B = 10000: binary 2000 pkts > family 1000 pkts > fine 400 pkts)` kernel.
-/

theorem iot_ids_energy_granularity_tradeoff_universal (B eBin eFam eFine Nfine : Nat)
    (h1 : eBin < eFam) (h2 : eFam < eFine) (hN : 1 ≤ Nfine) (hfit : Nfine * eFine ≤ B) :
    Nfine * eBin < Nfine * eFam ∧ Nfine * eFam < Nfine * eFine ∧ Nfine * eBin < B := by
  have ha : Nfine * eBin < Nfine * eFam := Nat.mul_lt_mul_of_pos_left h1 (by omega)
  have hb : Nfine * eFam < Nfine * eFine := Nat.mul_lt_mul_of_pos_left h2 (by omega)
  exact ⟨ha, hb, by omega⟩

theorem iot_ids_granularity_kernel :
    (10000 / 5 = 2000) ∧ (10000 / 10 = 1000) ∧ (10000 / 25 = 400) ∧ (400 < 1000) :=
  ⟨rfl, rfl, rfl, by decide⟩

#print axioms iot_ids_energy_granularity_tradeoff_universal
#print axioms iot_ids_granularity_kernel
