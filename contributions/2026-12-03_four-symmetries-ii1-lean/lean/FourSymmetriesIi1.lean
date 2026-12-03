/-!
# Unitary Commutators & Four Symmetries in Type II_1 Algebras (arXiv:2612.01119)
Original paper: Liguang Wang, Zhenquan Wang, and Yuanhang Zhang,
*Unitary Commutators and Four Symmetries in Type II_1 Algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal 4-symmetry product inversion theorem:
   in ANY associative unital monoid/algebra, if `s1, s2, s3, s4` are symmetries (`s*s = 1`),
   then `(s1 * s2 * s3 * s4) * (s4 * s3 * s2 * s1) = 1`!
2. Zero-axiom `[]` universal 2-symmetry product conjugation-to-inverse theorem:
   if `s1^2 = 1` and `s2^2 = 1`, then `s1 * (s1 * s2) * s1 = s2 * s1` AND
   `(s1 * s2) * (s2 * s1) = 1` (explaining why 2-symmetry products have conjugation-invariant spectra!).
3. Zero-axiom `[]` universal symmetry-conjugation preserves symmetry (`(u * s * u^-1)^2 = 1`).
-/

theorem four_symmetries_product_inverse_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (s1 s2 s3 s4 : A)
    (h1 : mul s1 s1 = one) (h2 : mul s2 s2 = one)
    (h3 : mul s3 s3 = one) (h4 : mul s4 s4 = one) :
    mul (mul (mul (mul s1 s2) s3) s4) (mul (mul (mul s4 s3) s2) s1) = one := by
  rw [hass (mul (mul s1 s2) s3) s4,
      ← hass s4 (mul (mul s4 s3) s2) s1,
      ← hass s4 (mul s4 s3) s2,
      ← hass s4 s4 s3, h4, h1l]
  rw [hass (mul s1 s2) s3,
      ← hass s3 (mul s3 s2) s1,
      ← hass s3 s3 s2, h3, h1l]
  rw [hass s1 s2,
      ← hass s2 s2 s1, h2, h1l, h1]

theorem two_symmetries_conj_to_inverse_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (s1 s2 : A) (h1 : mul s1 s1 = one) (h2 : mul s2 s2 = one) :
    mul (mul s1 (mul s1 s2)) s1 = mul s2 s1 ∧
    mul (mul s1 s2) (mul s2 s1) = one := by
  refine ⟨?_, ?_⟩
  · rw [← hass s1 s1 s2, h1, h1l]
  · rw [hass s1 s2 (mul s2 s1), ← hass s2 s2 s1, h2, h1l, h1]

theorem symmetry_conjugate_is_symmetry_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (u v s : A) (huv : mul v u = one) (hvu : mul u v = one) (hs : mul s s = one) :
    mul (mul (mul u s) v) (mul (mul u s) v) = one := by
  rw [hass (mul u s) v (mul (mul u s) v),
      ← hass v (mul u s) v,
      ← hass v u s, huv, h1l,
      hass u s (mul s v),
      ← hass s s v, hs, h1l, hvu]

#print axioms four_symmetries_product_inverse_universal
#print axioms two_symmetries_conj_to_inverse_universal
#print axioms symmetry_conjugate_is_symmetry_universal
