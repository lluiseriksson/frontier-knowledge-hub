/-!
# Latent Moral Endorsement Aggregate-Score Non-Identifiability Theorem (arXiv:2612.00398)
Original paper: Maciej Skorski, Mateusz Dubiel, Martin Theobald,
*Learning Latent Moral Endorsement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal non-identifiability witness proving polarized profile `(m + d, m - d)` and uniform profile `(m, m)` share identical aggregate sum `2 * m` while having strictly positive L1 endorsement divergence `2 * d` for every `d > 0`:
2. Zero-axiom `[]` MFT polarization kernel.
-/

def absM (x : Int) : Int := if 0 ≤ x then x else -x

theorem mft_aggregate_hides_polarization (m d : Int) (hd : 0 < d) :
    (m + d) + (m - d) = m + m ∧
    absM ((m + d) - m) + absM ((m - d) - m) = 2 * d := by
  unfold absM
  constructor
  · omega
  · split <;> split <;> omega

theorem mft_kernel : ((5 + 4) + (5 - 4) : Int) = 10 ∧ absM 4 + absM (-4) = 8 := by
  exact ⟨rfl, rfl⟩

#print axioms mft_aggregate_hides_polarization
#print axioms mft_kernel
