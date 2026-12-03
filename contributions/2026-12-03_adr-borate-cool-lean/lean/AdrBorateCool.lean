/-!
# Adiabatic Demagnetization Refrigeration (ADR): Isentropic Cooling & Dipolar Floor (arXiv:2612.03539)
Original paper: Cheng Su, Xinyang Liu, Tengfei Peng, Zihang Gao, Mingkai Gao, et al.,
*Crystal-Field-Dependent Magnetocaloric Effects in Triangular-Lattice Rare-Earth Borates: Insights into Sub-Kelvin Adiabatic Demagnetization Refrigeration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal isentropic ADR cooling-ratio theorem:
   for initial temperature `Ti > 0`, final/initial magnetic fields `0 < Bf < Bi`, and final
   temperature `Tf` satisfying the exact isentropic condition `Tf * Bi = Ti * Bf`, proves
   strict cooling `Tf < Ti` AND positive final temperature `0 < Tf`!
2. Zero-axiom `[]` `(Ti = 2000 mK, Bi = 5000 mT -> Bf = 100 mT gives Tf = 40 mK < 2000 mK)` kernel.
-/

theorem adr_isentropic_demagnetization_cooling_universal (Ti Tf Bi Bf : Nat)
    (hTi : 0 < Ti) (hBf : 0 < Bf) (hB : Bf < Bi) (hisen : Tf * Bi = Ti * Bf) :
    0 < Tf ∧ Tf < Ti := by
  have hpos : 0 < Tf := by
    match Tf, hisen with
    | 0, h =>
        simp only [Nat.zero_mul] at h
        have hp : 0 < Ti * Bf := Nat.mul_pos hTi hBf
        omega
    | _ + 1, _ => omega
  have hlt : Tf < Ti := by
    match Nat.decLt Tf Ti with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : Ti * Bi ≤ Tf * Bi := Nat.mul_le_mul_right Bi (by omega)
        have h2 : Ti * Bf < Ti * Bi := Nat.mul_lt_mul_of_pos_left hB hTi
        omega
  exact ⟨hpos, hlt⟩

theorem adr_borate_cool_kernel :
    (40 * 5000 = 2000 * 100) ∧ (40 < 2000) :=
  ⟨rfl, by decide⟩

#print axioms adr_isentropic_demagnetization_cooling_universal
#print axioms adr_borate_cool_kernel
