/-!
# Nested Trial Emulation with Competing Risks: CIF Partition & Survival Step (arXiv:2612.02261)
Original paper: Justin B. DeMonte, Bonnie E. Shook-Sa, Paul N. Zivich, and Michael G. Hudgens,
*Nested trial emulation in the presence of competing risks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete-time competing-risks CIF conservation & strict KM-bias theorem:
   for cleared-denominator current state `F1 + F2 + S = D` and step hazards `(h1, h2)` over `H`,
   proves that one discrete transition preserves exact partition
   `(H*F1 + S*h1) + (H*F2 + S*h2) + S*(H - h1 - h2) = H*D`, AND whenever `S > 0` and `h2 > 0`,
   the naive all-cause complement `H*D - S*(H - h1 - h2)` strictly exceeds `H*F1 + S*h1`!
2. Zero-axiom `[]` `(D=100, S=100, h1=10, h2=5, H=100 -> F1=10, F2=5, S'=85, sum=100)` kernel.
-/

theorem competing_risks_cif_step_conservation_universal (F1 F2 S D H h1 h2 : Int)
    (hpart : F1 + F2 + S = D) (hS : 0 < S) (hF2 : 0 ≤ F2) (hH : 0 < H) (hh2 : 0 < h2) :
    (H * F1 + S * h1) + (H * F2 + S * h2) + S * (H - h1 - h2) = H * D ∧
    H * F1 + S * h1 < H * D - S * (H - h1 - h2) := by
  have hcons : (H * F1 + S * h1) + (H * F2 + S * h2) + S * (H - h1 - h2) = H * D := by
    simp only [Int.mul_sub]
    have hsum : H * F1 + H * F2 + S * H = H * (F1 + F2 + S) := by
      rw [Int.mul_add H (F1 + F2) S, Int.mul_add H F1 F2, Int.mul_comm S H]
    rw [← hpart]
    omega
  have hbias : 0 < H * F2 + S * h2 := by
    have h1 : 0 ≤ H * F2 := Int.mul_nonneg (by omega) hF2
    have h2 : 0 < S * h2 := Int.mul_pos hS hh2
    omega
  exact ⟨hcons, by omega⟩

theorem nested_trial_cr_kernel :
    ((100 * 0 + 100 * 10) + (100 * 0 + 100 * 5) + 100 * (100 - 10 - 5) : Int) = 100 * 100 :=
  rfl

#print axioms competing_risks_cif_step_conservation_universal
#print axioms nested_trial_cr_kernel
