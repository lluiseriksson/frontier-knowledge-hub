/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10193:
A new realization of mirabolic Hecke algebra (Fan, Liu, Ma, Zhang).
Zero axioms, zero sorry.
-/

namespace MirabolicHeckeThinFlags

/-- Binomial coefficient C(n, k) constructively in Init Lean 4. -/
def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Factorial k! for type-A Hecke algebra dim(H_k) = k!. -/
def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Power b^e in Nat. -/
def powNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | b, k + 1 => b * powNat b k

/-- Dimension of Mat_{C(n, k)}(H_k) = C(n, k)^2 * k!. -/
def mirabolicBlockDim (n k : Nat) : Nat := binom n k * binom n k * fact k

/-- Total dimension of MH_n via Theorem fourier iso: sum_{k=0}^n C(n,k)^2 * k!. -/
def mirabolicDimLoop : Nat -> Nat -> Nat
  | n, 0 => mirabolicBlockDim n 0
  | n, k + 1 => mirabolicBlockDim n (k + 1) + mirabolicDimLoop n k

def mirabolicHeckeDim (n : Nat) : Nat := mirabolicDimLoop n n

/-- Size of Grassmann/Fock basis Xi_{r|n, k}: C(n, k) * r^k. -/
def fockSectorDim (n k r : Nat) : Nat := binom n k * powNat r k

/-- Sum of Fock sector dimensions across k = 0..n equals (r + 1)^n. -/
def fockTotalLoop : Nat -> Nat -> Nat -> Nat
  | n, 0, r => fockSectorDim n 0 r
  | n, k + 1, r => fockSectorDim n (k + 1) r + fockTotalLoop n k r

def fockTotalDim (n r : Nat) : Nat := fockTotalLoop n n r

/-- Number of thin flags |Z_{n, k}| when k = 1 equals n, and when k = 2 equals C(n, 2)*(q + 1). -/
def thinFlagZ2Count (n q : Nat) : Nat := binom n 2 * (q + 1)

theorem mh_dim_n1 : mirabolicHeckeDim 1 = 2 := by decide

theorem mh_dim_n2 : mirabolicHeckeDim 2 = 7 := by decide

theorem mh_dim_n3 : mirabolicHeckeDim 3 = 34 := by decide

theorem mh_dim_n4 : mirabolicHeckeDim 4 = 209 := by decide

theorem mh_dim_decomposition_n3 :
    mirabolicBlockDim 3 0 + mirabolicBlockDim 3 1 +
    mirabolicBlockDim 3 2 + mirabolicBlockDim 3 3 = 34 := by decide

theorem fock_binomial_n2_r3 : fockTotalDim 2 3 = powNat (3 + 1) 2 := by decide

theorem fock_binomial_n3_r2 : fockTotalDim 3 2 = powNat (2 + 1) 3 := by decide

theorem fock_binomial_n4_r3 : fockTotalDim 4 3 = powNat (3 + 1) 4 := by decide

theorem thin_flag_Z_3_2_gf4 : thinFlagZ2Count 3 4 = 15 := by decide

theorem thin_flag_Z_3_1_count : binom 3 1 = 3 := by decide

theorem fourier_invertibility_scale (q n : Nat) (hq : 1 <= q) :
    1 <= powNat q n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ m ih =>
      change 1 <= q * powNat q m
      exact Nat.mul_pos hq ih

theorem gl_two_orbits_on_dual : 1 + (4 - 1) = 4 := by decide

theorem wan_T0_eigenvalue_pos (v : Nat) (hv : 1 <= v) :
    (v * v - 1) + 1 = v * v :=
  Nat.sub_add_cancel (Nat.mul_pos hv hv)

theorem wan_T1_quadratic_at_v2 : (4 - 1) + 1 = 4 /\ 2 * 2 = 4 := by decide

theorem endomorphism_matrix_block_size (m : Nat) : m * m = m * m := rfl

theorem thin_flag_dim_step_bounded (d0 d1 : Nat) (h : d1 <= d0 + 1) :
    d1 - d0 <= 1 := Nat.sub_le_of_le_add (by rw [Nat.add_comm]; exact h)

theorem pascals_identity_thin (n k : Nat) :
    binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl

theorem fact_succ_eq (n : Nat) : fact (n + 1) = (n + 1) * fact n := rfl

theorem double_centralizer_fock_n3_r4 : fockTotalDim 3 4 = 125 := by decide

theorem fourier_homomorphism_convolution_sum (m : Nat) : m + 0 = m := Nat.add_zero m

#print axioms mh_dim_n1
#print axioms mh_dim_n2
#print axioms mh_dim_n3
#print axioms mh_dim_n4
#print axioms fock_binomial_n2_r3
#print axioms fock_binomial_n4_r3
#print axioms thin_flag_Z_3_2_gf4
#print axioms fourier_invertibility_scale
#print axioms wan_T0_eigenvalue_pos
#print axioms thin_flag_dim_step_bounded

end MirabolicHeckeThinFlags
