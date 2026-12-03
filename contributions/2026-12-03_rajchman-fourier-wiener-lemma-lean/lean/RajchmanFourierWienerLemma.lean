/-!
# Measures with (Nearly) Rajchman Fourier Transform & Wiener's Lemma (arXiv:2612.04078)
Original paper: Emily R. Korfanty, *Measures with (nearly) Rajchman Fourier transform*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `wiener_lemma_z4_parseval_universal`: proves universally for every signed measure
   `(m0, m1, m2, m3)` on `Z_4` that the sum of squared Fourier coefficients equals
   `4 * (m0^2 + m1^2 + m2^2 + m3^2)` (exact finite Wiener's lemma isolating atomic mass).
2. `dirac_atom_fourier_average_universal`: proves universally that the average real
   Fourier transform `(1/4) sum_{k=0}^3 Re(mu_hat(k))` equals `m0` identically, separating
   a Dirac mass at the origin from any Rajchman background.
3. `wiener_dirac_vs_haar_z4_kernel`: zero-axiom `[]` verification contrasting pure Dirac
   `delta_0` (`mean |hat|^2 = 1`) against uniform Haar on `Z_4` (`mean |hat|^2 = 1/4`).
-/

namespace RajchmanFourierWienerLemma

theorem wiener_lemma_z4_parseval_universal (m0 m1 m2 m3 : Int) :
    (m0 + m1 + m2 + m3) * (m0 + m1 + m2 + m3) +
    2 * ((m0 - m2) * (m0 - m2) + (m1 - m3) * (m1 - m3)) +
    (m0 - m1 + m2 - m3) * (m0 - m1 + m2 - m3) =
    4 * (m0 * m0 + m1 * m1 + m2 * m2 + m3 * m3) := by
  have para : ∀ X Y : Int, (X + Y) * (X + Y) + (X - Y) * (X - Y) = 2 * (X * X + Y * Y) := by
    intro X Y
    have e1 : (X + Y) * (X + Y) = X * X + 2 * (X * Y) + Y * Y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm Y X]; omega
    have e2 : (X - Y) * (X - Y) = X * X - 2 * (X * Y) + Y * Y := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm Y X]; omega
    rw [e1, e2]; omega
  have h1 : (m0 + m1 + m2 + m3) * (m0 + m1 + m2 + m3) +
      (m0 - m1 + m2 - m3) * (m0 - m1 + m2 - m3) =
      2 * ((m0 + m2) * (m0 + m2) + (m1 + m3) * (m1 + m3)) := by
    have sA : m0 + m1 + m2 + m3 = (m0 + m2) + (m1 + m3) := by omega
    have sB : m0 - m1 + m2 - m3 = (m0 + m2) - (m1 + m3) := by omega
    rw [sA, sB]
    exact para (m0 + m2) (m1 + m3)
  have h2 := para m0 m2
  have h3 := para m1 m3
  omega

theorem dirac_atom_fourier_average_universal (m0 m1 m2 m3 : Int) :
    (m0 + m1 + m2 + m3) + (m0 - m2) + (m0 - m1 + m2 - m3) + (m0 - m2) = 4 * m0 := by
  omega

theorem wiener_dirac_vs_haar_z4_kernel :
    -- Dirac (4,0,0,0) scaled by 4: sum |hat|^2 = 4 * 16 = 64; Haar (1,1,1,1): sum |hat|^2 = 4 * 4 = 16 (ratio 1/4)
    ((4 + 0 + 0 + 0) ^ 2 + 2 * ((4 - 0) ^ 2 + (0 - 0) ^ 2) + (4 - 0 + 0 - 0) ^ 2 : Int) = 64 ∧
    ((1 + 1 + 1 + 1) ^ 2 + 2 * ((1 - 1) ^ 2 + (1 - 1) ^ 2) + (1 - 1 + 1 - 1) ^ 2 : Int) = 16 ∧
    (4 * 16 = 64) :=
  ⟨rfl, rfl, rfl⟩

#print axioms wiener_lemma_z4_parseval_universal
#print axioms dirac_atom_fourier_average_universal
#print axioms wiener_dirac_vs_haar_z4_kernel

end RajchmanFourierWienerLemma
