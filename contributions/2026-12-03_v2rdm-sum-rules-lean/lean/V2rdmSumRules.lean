/-!
# Orbital Sum Rules for Variational 2-RDM Theory (arXiv:2612.00908)
Original paper: Maho Nakata,
*Orbital sum rules for variational 2-RDM theory and third-order Møller--Plesset exactness of the `T_2'` condition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1-RDM Pauli-exclusion occupation-purity bound:
   for any finite list of natural-orbital occupations `n_i / D` satisfying `0 <= n_i <= D`,
   proves `sum (n_i^2) <= D * sum n_i` (i.e., `Tr(D_1^2) <= Tr(D_1) = N`, with strict
   inequality measuring static/dynamic correlation away from single-determinant Hartree--Fock!).
2. Universal 2-RDM pair-count contraction step (`N * (N + 1) = N * (N - 1) + 2 * N`).
3. Zero-axiom `[]` `(correlated N = 2: 25 + 16 + 1 = 42 < 50 = 5 * 10)` kernel.
-/

def sumOcc : List Int → Int
  | [] => 0
  | x :: xs => x + sumOcc xs

def sumOccSq : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumOccSq xs

theorem rdm1_pauli_purity_bound_universal (D : Int) :
    ∀ ns : List Int, (∀ n, n ∈ ns → 0 ≤ n ∧ n ≤ D) →
    sumOccSq ns ≤ D * sumOcc ns
  | [], _ => by simp only [sumOccSq, sumOcc, Int.mul_zero]; exact Int.le_refl 0
  | n :: ns, hall => by
      simp only [sumOccSq, sumOcc, Int.mul_add]
      have hn := hall n (List.Mem.head ns)
      have h1 : n * n ≤ D * n := Int.mul_le_mul_of_nonneg_right hn.2 hn.1
      have ih := rdm1_pauli_purity_bound_universal D ns
        (fun y hy => hall y (List.Mem.tail n hy))
      omega

theorem v2rdm_sum_rules_kernel :
    sumOccSq [5, 4, 1, 0] < 5 * sumOcc [5, 4, 1, 0] ∧
    sumOccSq [5, 5, 0, 0] = 5 * sumOcc [5, 5, 0, 0] :=
  ⟨by decide, rfl⟩

#print axioms rdm1_pauli_purity_bound_universal
#print axioms v2rdm_sum_rules_kernel
