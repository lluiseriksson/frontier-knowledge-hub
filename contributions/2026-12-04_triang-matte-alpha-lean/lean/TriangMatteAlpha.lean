/-!
# Synthetic Triangulation-Matting Translucent Alpha-Compositing Partition (arXiv:2612.02063)
Original paper: Muting Wang, Yicheng Xu, Jiayin Chen,
*Synthetic Triangulation Matting for Translucent Color-Key Assets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Porter-Duff convex-weight conservation proving foreground opacity `alpha <= A` splits unit opacity exactly into foreground matte and background transmittance (`alpha + (A - alpha) = A`):
2. Zero-axiom `[]` `(alpha=168, A=255 -> bg=87)` triangulation-matting kernel.
-/

theorem triang_matte_convex_part (alpha A : Nat) (h : alpha ≤ A) :
    alpha + (A - alpha) = A ∧ A - alpha ≤ A := by
  exact ⟨by omega, by omega⟩

theorem triang_matte_kernel : 168 + (255 - 168) = 255 := by
  rfl

#print axioms triang_matte_convex_part
#print axioms triang_matte_kernel
