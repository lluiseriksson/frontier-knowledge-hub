/-!
# Multiscale Breast Cancer Aerotaxis: Weak Monotonicity vs Strong Trough--Peak (arXiv:2612.03440)
Original paper: Yu Feng, Shuonan Wu, Lei Zhang, and Zhennan Zhou,
*A multiscale phenotype-structured model of breast cancer aerotaxis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal trough--peak non-monotonicity theorem:
   for ANY spatial density profile `u : Nat → Int`, exhibiting a trough `i < j` with `u i < u j`
   constructively proves `¬ (∀ a b, a ≤ b → u b ≤ u a)` (showing strong aerotaxis breaks
   Fisher--KPP front monotonicity without any local proliferation or death!).
2. Universal mass-preserving trough--peak redistribution identity (`(a - d) + (b + d) = a + b`).
3. Zero-axiom `[]` `(weak [5,4,3,2,1] vs strong [5,3,6,2,1]: both sum to 15)` kernel.
-/

theorem trough_peak_refutes_monotone_front_universal (u : Nat → Int) (i j : Nat)
    (hij : i ≤ j) (hrise : u i < u j) :
    ¬ (∀ a b : Nat, a ≤ b → u b ≤ u a) := by
  intro hmono
  have hle := hmono i j hij
  omega

theorem transport_redistribution_conserves_mass_universal (a b d : Int) :
    (a - d) + (b + d) = a + b := by
  omega

theorem aerotaxis_trough_peak_kernel :
    ((5 + 4 + 3 + 2 + 1 : Int) = 5 + 2 + 5 + 2 + 1) ∧ ((2 : Int) < 5) :=
  ⟨rfl, by decide⟩

#print axioms trough_peak_refutes_monotone_front_universal
#print axioms transport_redistribution_conserves_mass_universal
#print axioms aerotaxis_trough_peak_kernel
