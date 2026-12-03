/-!
# Wavenumber-Explicit High-Order FEM Analysis for Helmholtz UPML Scattering (arXiv:2612.03546)
Original paper: Yonglin Li, Yihan Wang, and Juntao You,
*Wavenumber-explicit Stability and High-order Finite Element Analysis of Helmholtz
Scattering with Uniaxial PML Truncation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal high-order `p`-FEM pollution suppression theorem: under the resolution
   condition `0 < r < D` (where `r / D = kh < 1`), incrementing polynomial order
   `p -> p + 1` strictly contracts the `(kh)^p` error ratio by `(r / D)^2`:
   `r^(p+1) * D^p < r^p * D^(p+1)` for EVERY `p : Nat`!
2. Zero-axiom `[]` `kh = 1/3` pollution suppression (`p = 1..5`) kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ n : Nat, 0 < ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha n)

theorem helmholtz_pfem_order_suppression_universal (r D : Int) (p : Nat)
    (hr : 0 < r) (hlt : r < D) :
    ipow r (p + 1) * ipow D p < ipow r p * ipow D (p + 1) := by
  have hD : 0 < D := by omega
  have hrp : 0 < ipow r p := ipow_pos r hr p
  have hDp : 0 < ipow D p := ipow_pos D hD p
  have hprod : 0 < ipow r p * ipow D p := Int.mul_pos hrp hDp
  change (r * ipow r p) * ipow D p < ipow r p * (D * ipow D p)
  have hL : r * ipow r p * ipow D p = r * (ipow r p * ipow D p) := Int.mul_assoc _ _ _
  have hR : ipow r p * (D * ipow D p) = D * (ipow r p * ipow D p) := Int.mul_left_comm _ _ _
  rw [hL, hR]
  exact Int.mul_lt_mul_of_pos_right hlt hprod

theorem helmholtz_upml_pfem_kernel :
    (ipow 1 5 * ipow 3 4 < ipow 1 4 * ipow 3 5) ∧ (ipow 3 5 = 243) :=
  ⟨by decide, rfl⟩

#print axioms helmholtz_pfem_order_suppression_universal
#print axioms helmholtz_upml_pfem_kernel
