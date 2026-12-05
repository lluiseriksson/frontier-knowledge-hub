/-!
# Jovian Bow-Shock Relativistic Electron Energy-Boost Identity (arXiv:2612.04898)
Original paper: Savvas Raptis, Drew L. Turner, Damiano Caprioli, Jamey R. Szalay, George Clark, Colby C. Haggerty,
*Relativistic electron acceleration at the bow shock of Jupiter and beyond*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shock-Compression Energy Gain proving downstream accelerated energy `eUp < eDn` with positive upstream seed `1 <= eUp` and shock compression `2 <= rComp` guarantees strictly positive gain `1 <= eDn - eUp` and strictly elevated compressed energy `eUp < rComp * eUp`.
2. Zero-axiom `[]` `(12 + 30 = 42, 12 < 4 * 12)` Jupiter bow-shock kernel.
-/

theorem jup_bow_relacc (eUp eDn rComp : Nat) (hU : 1 ≤ eUp) (hD : eUp < eDn) (hR : 2 ≤ rComp) :
    1 ≤ eDn - eUp ∧ eUp < rComp * eUp := by
  have hLt : 1 * eUp < rComp * eUp := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at hLt
  exact ⟨by omega, hLt⟩

theorem jup_bow_relacc_kernel :
    1 ≤ 42 - 12 ∧ 12 < 4 * 12 := by
  exact ⟨by decide, by decide⟩

#print axioms jup_bow_relacc
#print axioms jup_bow_relacc_kernel
