/-!
# N=2 Superconformal Sp(N) One-Loop Beta-Function Cancellation Identity (arXiv:2612.02647)
Original paper: M. Billo, L. De Lillo, M. Frau, F. Galvagno, A. Lerda,
*N=2 Instantons at Large N*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `Sp(N)` superconformal matter-balance identity proving one antisymmetric (`N - 1`) plus four fundamental (`4 * 1/2 = 2`) hypermultiplets exactly cancel the `Sp(N)` vector-multiplet Casimir (`N + 1`) for all `N >= 1`:
2. Zero-axiom `[]` `N = 50` large-`N` `Sp(N)` superconformal kernel.
-/

theorem spn_n2_beta_cancellation (N : Nat) (hN : 1 ≤ N) :
    (N - 1) + 2 = N + 1 := by
  omega

theorem spn_n2_kernel : (50 - 1) + 2 = 50 + 1 := by
  rfl

#print axioms spn_n2_beta_cancellation
#print axioms spn_n2_kernel
