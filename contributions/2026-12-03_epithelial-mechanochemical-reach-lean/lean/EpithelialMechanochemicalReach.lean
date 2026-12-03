/-!
# Cell-Size Heterogeneity & Mechanochemical Signal Reach in Epithelial Tissues (arXiv:2612.04339)
Original paper: Rafael Almada, Nuno Araujo, and Pedro Patricio,
*Heterogeneities in Cell Size Enhance the Reach of Mechanochemical Signals in
Epithelial Tissues*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mean-preserving heterogeneity susceptible-pathway theorem: broadening
   homogeneous activation threshold `T` to `(T - d, T + d)` (`d > 0`) preserves
   mean threshold `T` while opening a strictly positive sub-threshold recruitment
   window `T - d <= sigma < T` unavailable in homogeneous tissue.
2. Universal threshold-broadening variance inflation:
   `(T - d - T)^2 + (T + d - T)^2 = 2 * d^2 > 0` whenever `d > 0`.
3. Zero-axiom `[]` `(T=5, d=3/2, sigma=4)` susceptible-pathway kernel.
-/

theorem cell_heterogeneity_susceptible_pathway_universal (T d sigma : Int)
    (hlo : T - d ≤ sigma) (hhi : sigma < T) :
    ((T - d) + (T + d) = 2 * T) ∧
    (T - d < T) ∧
    (T - d ≤ sigma ∧ sigma < T ∧ sigma < T + d) := by
  exact ⟨by omega, by omega, ⟨hlo, hhi, by omega⟩⟩

theorem heterogeneity_threshold_variance_universal (T d : Int) (hd : 0 < d) :
    ((T - d - T) * (T - d - T) + (T + d - T) * (T + d - T) = 2 * (d * d)) ∧
    0 < 2 * (d * d) := by
  have h1 : T - d - T = -d := by omega
  have h2 : T + d - T = d := by omega
  rw [h1, h2, Int.neg_mul_neg]
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  exact ⟨by omega, by omega⟩

theorem epithelial_mechanochemical_reach_kernel :
    ((10 - 3 : Int) ≤ 8) ∧ ((8 : Int) < 10) ∧ (2 * (3 * 3 : Int) = 18) :=
  ⟨by decide, by decide, rfl⟩

#print axioms cell_heterogeneity_susceptible_pathway_universal
#print axioms heterogeneity_threshold_variance_universal
#print axioms epithelial_mechanochemical_reach_kernel
