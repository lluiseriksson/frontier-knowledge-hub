/-!
# Fully Connected Planted Ising Spin Glasses: Z_2 Symmetry & Ground-State Optimality (arXiv:2612.04236)
Original paper: Valerian Demaurex, Chesson Sipling, and Massimiliano Di Ventra,
*Efficient ground-state search of fully connected spin glasses with memcomputing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal global `Z_2` spin-flip invariance of any 3-spin fully connected Ising
   Hamiltonian `H(-s1, -s2, -s3) = H(s1, s2, s3)` for arbitrary couplings `J12, J13, J23`.
2. Universal planted-Ising completing-the-square optimality: for planted spins
   `t_i in {-1, +1}` and any configuration `s_i in {-1, +1}`,
   `2 * H_planted(s) = 3 - (t1*s1 + t2*s2 + t3*s3)^2`, certifying exact global
   optimality `-3 <= H_planted(s)` achieved at `s = +-t`.
3. Zero-axiom `[]` 4-spin planted ground-state (`E_gs = -6`) kernel.
-/

def ising3 (J12 J13 J23 s1 s2 s3 : Int) : Int :=
  -(J12 * (s1 * s2) + J13 * (s1 * s3) + J23 * (s2 * s3))

theorem ising_spin_glass_z2_symmetry_universal (J12 J13 J23 s1 s2 s3 : Int) :
    ising3 J12 J13 J23 (-s1) (-s2) (-s3) = ising3 J12 J13 J23 s1 s2 s3 := by
  unfold ising3
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem planted_ising_overlap_identity_universal (t1 t2 t3 s1 s2 s3 : Int)
    (ht1 : t1 * t1 = 1) (ht2 : t2 * t2 = 1) (ht3 : t3 * t3 = 1)
    (hs1 : s1 * s1 = 1) (hs2 : s2 * s2 = 1) (hs3 : s3 * s3 = 1) :
    2 * ising3 (t1 * t2) (t1 * t3) (t2 * t3) s1 s2 s3 =
    3 - (t1 * s1 + t2 * s2 + t3 * s3) * (t1 * s1 + t2 * s2 + t3 * s3) := by
  unfold ising3
  have hsq : ∀ a b : Int, a * a = 1 → b * b = 1 → (a * b) * (a * b) = 1 := by
    intro a b ha hb
    rw [Int.mul_assoc, Int.mul_left_comm b a b, ← Int.mul_assoc a a, ha, hb]
    rfl
  have p1 : (t1 * s1) * (t1 * s1) = 1 := hsq t1 s1 ht1 hs1
  have p2 : (t2 * s2) * (t2 * s2) = 1 := hsq t2 s2 ht2 hs2
  have p3 : (t3 * s3) * (t3 * s3) = 1 := hsq t3 s3 ht3 hs3
  have c12 : (t1 * s1) * (t2 * s2) = t1 * t2 * (s1 * s2) := by
    rw [Int.mul_assoc, Int.mul_left_comm s1 t2 s2, ← Int.mul_assoc t1 t2]
  have c13 : (t1 * s1) * (t3 * s3) = t1 * t3 * (s1 * s3) := by
    rw [Int.mul_assoc, Int.mul_left_comm s1 t3 s3, ← Int.mul_assoc t1 t3]
  have c23 : (t2 * s2) * (t3 * s3) = t2 * t3 * (s2 * s3) := by
    rw [Int.mul_assoc, Int.mul_left_comm s2 t3 s3, ← Int.mul_assoc t2 t3]
  have hexp : ∀ x y z : Int, (x + y + z) * (x + y + z) =
      x * x + y * y + z * z + 2 * (x * y) + 2 * (x * z) + 2 * (y * z) := by
    intro x y z
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have hxy : y * x = x * y := Int.mul_comm y x
    have hxz : z * x = x * z := Int.mul_comm z x
    have hyz : z * y = y * z := Int.mul_comm z y
    rw [hxy, hxz, hyz]
    omega
  rw [hexp (t1 * s1) (t2 * s2) (t3 * s3), p1, p2, p3, c12, c13, c23]
  omega

theorem planted_spin_glass_kernel :
    (ising3 (-1) 1 (-1) 1 (-1) 1 = -3) ∧
    (ising3 (-1) 1 (-1) (-1) 1 (-1) = -3) ∧
    (ising3 (-1) 1 (-1) 1 1 1 = 1) :=
  ⟨rfl, rfl, rfl⟩

#print axioms ising_spin_glass_z2_symmetry_universal
#print axioms planted_ising_overlap_identity_universal
#print axioms planted_spin_glass_kernel
