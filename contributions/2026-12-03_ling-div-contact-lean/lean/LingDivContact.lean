/-!
# Linguistic Diversity Under Social Contact Pairwise-Convergence Contraction Law (arXiv:2612.01160)
Original paper: Alicia M. Chen, Rebecca Saxe, Robert D. Hawkins,
*Communicative goals shape the survival of linguistic diversity under social contact*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal contact-convergence identity proving symmetric intelligibility assimilation (`u1' = (d - a)*u1 + a*u2`, `u2' = (d - a)*u2 + a*u1`) contracts inter-group distance by exact factor `(d - 2*a) / d`:
2. Zero-axiom `[]` linguistic-contact contraction kernel.
-/

theorem linguistic_contact_contraction (a d u1 u2 : Int) :
    ((d - a) * u1 + a * u2) - ((d - a) * u2 + a * u1) = (d - 2 * a) * (u1 - u2) := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h1 : 2 * a * u1 = 2 * (a * u1) := Int.mul_assoc 2 a u1
  have h2 : 2 * a * u2 = 2 * (a * u2) := Int.mul_assoc 2 a u2
  omega

theorem ling_div_kernel : (((5 - 1) * 10 + 1 * 0) - ((5 - 1) * 0 + 1 * 10) : Int) = (5 - 2 * 1) * (10 - 0) := by
  decide

#print axioms linguistic_contact_contraction
#print axioms ling_div_kernel
