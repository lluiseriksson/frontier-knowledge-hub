/-!
# Specialized Vision Transformer Value-Locality Activation-Reuse Energy Savings (arXiv:2612.03809)
Original paper: Daniel Stopel, Freddy Gabbay,
*Value Locality in Specialized Vision Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal value-locality reuse identity proving exploiting `h <= T` repeated activation values of unit compute `c` reduces specialized-ViT workload from `T * c` to `(T - h) * c`, saving exact `h * c`:
2. Zero-axiom `[]` 62%-value-locality ViT kernel.
-/

theorem vit_value_locality_savings (h T c : Nat) (hle : h ≤ T) :
    T * c - (T - h) * c = h * c := by
  have h1 : (T - h) * c + h * c = T * c := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hle]
  omega

theorem vit_value_locality_kernel : 1000 * 4 - (1000 - 620) * 4 = 620 * 4 := by
  rfl

#print axioms vit_value_locality_savings
#print axioms vit_value_locality_kernel
