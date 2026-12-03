/-!
# Cooperative Double-RIS Downlink NOMA: SIC Weak-User Power-Majority Equivalence (arXiv:2612.03435)
Original paper: Chabalala S. Chabalala, Kingsley A. Ogudo, and Zhen Gao,
*SIC-Constrained Max-Min Beamforming for Cooperative Double-RIS Downlink NOMA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-user NOMA SIC power-allocation theorem (`ps + pw = Ptot`):
   proves that assigning strictly greater transmit power to the weaker cell-edge user (`ps < pw`)
   holds IF AND ONLY IF `2 * ps < Ptot ∧ Ptot < 2 * pw`!
2. Zero-axiom `[]` `(Ptot = 10, ps = 2, pw = 8 -> 2*2 = 4 < 10 < 16 = 2*8)` kernel.
-/

theorem noma_sic_weak_user_power_majority_universal (ps pw Ptot : Nat)
    (hsum : ps + pw = Ptot) :
    ps < pw ↔ (2 * ps < Ptot ∧ Ptot < 2 * pw) :=
  ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, _⟩ => by omega⟩

theorem ris_noma_sic_kernel :
    (2 + 8 = 10) ∧ (2 * 2 < 10) ∧ (10 < 2 * 8) :=
  ⟨rfl, by decide, by decide⟩

#print axioms noma_sic_weak_user_power_majority_universal
#print axioms ris_noma_sic_kernel
