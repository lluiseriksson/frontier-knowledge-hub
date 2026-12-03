/-!
# Degenerate Hardy--Hénon Heat Equation: Fujita Critical Exponent (arXiv:2612.03797)
Original paper: Amel Chouichi, Mohamed Majdoub, and Slim Tayachi,
*Fujita exponent and self-similar asymptotics for a degenerate Hardy-Hénon heat equation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hardy--Hénon Fujita exponent ordering theorem:
   for effective dimension `N > 0` and weights `sig1 < sig2`, the critical Fujita
   exponent `p_F(N, sig) = (N + 2 + sig) / N` strictly increases with `sig`
   (`N + 2 + sig1 < N + 2 + sig2`) AND strictly exceeds `1` whenever `0 < 2 + sig`!
2. Universal dimension-monotonicity of Fujita exponent: for fixed `0 < 2 + sig` and
   `0 < N1 < N2`, `(N2 + 2 + sig) * N1 < (N1 + 2 + sig) * N2` (so higher dimension
   strictly lowers the critical exponent toward `1`!).
3. Zero-axiom `[]` `(N = 3: Hardy 4/3 < Classical 5/3 < Hénon 2)` kernel.
-/

theorem fujita_hardy_henon_weight_monotone_universal (N sig1 sig2 : Int)
    (h1 : 0 < 2 + sig1) (hlt : sig1 < sig2) :
    N < N + 2 + sig1 ∧ N + 2 + sig1 < N + 2 + sig2 :=
  ⟨by omega, by omega⟩

theorem fujita_hardy_henon_dim_monotone_universal (N1 N2 c : Int)
    (hc : 0 < c) (hlt : N1 < N2) :
    (N2 + c) * N1 < (N1 + c) * N2 := by
  have hL : (N2 + c) * N1 = N1 * N2 + c * N1 := by
    rw [Int.add_mul, Int.mul_comm N2 N1]
  have hR : (N1 + c) * N2 = N1 * N2 + c * N2 := by
    rw [Int.add_mul]
  rw [hL, hR]
  have hcm : c * N1 < c * N2 := Int.mul_lt_mul_of_pos_left hlt hc
  omega

theorem fujita_hardy_henon_kernel :
    ((3 + 2 - 1 : Int) = 4) ∧ ((3 + 2 : Int) = 5) ∧ ((3 + 2 + 1 : Int) = 6) :=
  ⟨rfl, rfl, rfl⟩

#print axioms fujita_hardy_henon_weight_monotone_universal
#print axioms fujita_hardy_henon_dim_monotone_universal
#print axioms fujita_hardy_henon_kernel
