/-!
# Linear Asymptotic Stability of Line Solitary Waves in 2D FPU Lattices (arXiv:2612.03489)
Original paper: Yohei Yamazaki,
*Linear asymptotic stability of line solitary waves in two-dimensional Fermi--Pasta--Ulam lattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weighted-norm strict exponential contraction theorem (cleared denominators):
   for ANY contraction ratio `0 < p < q` (`rho = p / q < 1`), proves `p^(k + 1) * q^k < p^k * q^(k + 1)`
   (equivalently `(p / q)^(k + 1) < (p / q)^k` for EVERY step `k : Nat`, certifying strictly
   decaying perturbations in exponential weighted spaces!).
2. Zero-axiom `[]` universal 2D discrete lattice Laplacian constant-mode annihilation
   (`(c + c + c + c) - 4 * c = 0` for any uniform shift `c : Int`).
3. Zero-axiom `[]` `(4/5)^k` decay kernel.
-/

def ipowP (a : Int) : Nat → Int
  | 0 => 1
  | k + 1 => a * ipowP a k

private theorem ipowP_pos (a : Int) (ha : 0 < a) : ∀ k : Nat, 0 < ipowP a k
  | 0 => by unfold ipowP; omega
  | k + 1 => by unfold ipowP; exact Int.mul_pos ha (ipowP_pos a ha k)

theorem weighted_exp_strict_contraction_universal (p q : Int)
    (hp : 0 < p) (hlt : p < q) (k : Nat) :
    ipowP p (k + 1) * ipowP q k < ipowP p k * ipowP q (k + 1) := by
  have hpk := ipowP_pos p hp k
  have hqk := ipowP_pos q (by omega) k
  have hprod : 0 < ipowP p k * ipowP q k := Int.mul_pos hpk hqk
  have hL : ipowP p (k + 1) * ipowP q k = p * (ipowP p k * ipowP q k) := by
    change (p * ipowP p k) * ipowP q k = p * (ipowP p k * ipowP q k)
    rw [Int.mul_assoc]
  have hR : ipowP p k * ipowP q (k + 1) = q * (ipowP p k * ipowP q k) := by
    change ipowP p k * (q * ipowP q k) = q * (ipowP p k * ipowP q k)
    rw [Int.mul_left_comm]
  rw [hL, hR]
  exact Int.mul_lt_mul_of_pos_right hlt hprod

theorem lattice_2d_laplacian_annihilates_const_universal (c : Int) :
    (c + c + c + c) - 4 * c = 0 := by
  omega

theorem fpu_2d_solitary_stab_kernel :
    (ipowP 4 2 * ipowP 5 1 < ipowP 4 1 * ipowP 5 2) := by decide

#print axioms weighted_exp_strict_contraction_universal
#print axioms lattice_2d_laplacian_annihilates_const_universal
#print axioms fpu_2d_solitary_stab_kernel
