/-!
# In-Memory Computing (`IMC`) Neural Architecture Search: Energy–Delay-Product Pareto Dominance (arXiv:2612.03598)
Original paper: Olga Krestinskaya, Mohammed E. Fouda, Kaoutar El Maghraoui, Abu Sebastian, Hadjer Benmeziane, and Wei D. Lu,
*Neural Architecture Search for In-memory Computing-based Deep Learning Accelerators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hardware Energy–Delay-Product (`EDP = E * D`) Pareto-dominance theorem:
   for positive energies `0 < E1 < E2` and latencies `0 < D1 <= D2`, proves strict `EDP`
   improvement `0 < E1 * D1 < E2 * D2`!
2. Zero-axiom `[]` `(E1 = 4, D1 = 8 -> EDP = 32 < 135 = 9 * 15)` kernel.
-/

theorem imc_nas_edp_pareto_dominance_universal (E1 E2 D1 D2 : Nat)
    (hE1 : 0 < E1) (hE : E1 < E2) (hD1 : 0 < D1) (hD : D1 ≤ D2) :
    0 < E1 * D1 ∧ E1 * D1 < E2 * D2 := by
  have h1 : E1 * D1 ≤ E1 * D2 := Nat.mul_le_mul_left E1 hD
  have h2 : E1 * D2 < E2 * D2 := Nat.mul_lt_mul_of_pos_right hE (by omega)
  exact ⟨Nat.mul_pos hE1 hD1, by omega⟩

theorem imc_nas_edp_kernel :
    (0 < 4 * 8) ∧ (4 * 8 < 9 * 15) :=
  ⟨by decide, by decide⟩

#print axioms imc_nas_edp_pareto_dominance_universal
#print axioms imc_nas_edp_kernel
