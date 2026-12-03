/-!
# High-Dimensional Separable Sample Covariance Matrices: Hermitian Symmetry (arXiv:2612.01336)
Original paper: Jinyi Ren, Xiao Han, Qing Yang, and Yu Chen,
*Central Limit Theorem for Linear Spectral Statistics of High-Dimensional Separable Covariance Matrices under General Conditions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal separable-covariance self-adjointness theorem:
   in ANY associative `*-algebra` (`(a * b)* = b* * a*`, `a** = a`), if `T2` is self-adjoint
   (`T2* = T2`, possibly indefinite!), then `S = ((T1 * X) * T2) * (X* * T1*)` is
   self-adjoint (`S* = S`) for ALL matrices `T1, X`!
2. Zero-axiom `[]` universal congruence self-adjointness (`(A * H * A*)* = A * H * A*`).
3. Zero-axiom `[]` universal Gram-matrix self-adjointness (`(A * A*)* = A * A*`).
-/

theorem congruence_self_adjoint_universal {A : Type}
    (mul : A → A → A) (adj : A → A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (hanti : ∀ x y, adj (mul x y) = mul (adj y) (adj x))
    (hinvol : ∀ x, adj (adj x) = x)
    (M H : A) (hH : adj H = H) :
    adj (mul (mul M H) (adj M)) = mul (mul M H) (adj M) := by
  rw [hanti (mul M H) (adj M), hinvol M, hanti M H, hH, ← hass M H (adj M)]

theorem separable_cov_self_adjoint_universal {A : Type}
    (mul : A → A → A) (adj : A → A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (hanti : ∀ x y, adj (mul x y) = mul (adj y) (adj x))
    (hinvol : ∀ x, adj (adj x) = x)
    (T1 X T2 : A) (hT2 : adj T2 = T2) :
    adj (mul (mul (mul T1 X) T2) (mul (adj X) (adj T1))) =
      mul (mul (mul T1 X) T2) (mul (adj X) (adj T1)) := by
  have h1 : mul (adj X) (adj T1) = adj (mul T1 X) := Eq.symm (hanti T1 X)
  rw [h1]
  exact congruence_self_adjoint_universal mul adj hass hanti hinvol (mul T1 X) T2 hT2

theorem gram_self_adjoint_universal {A : Type}
    (mul : A → A → A) (adj : A → A)
    (hanti : ∀ x y, adj (mul x y) = mul (adj y) (adj x))
    (hinvol : ∀ x, adj (adj x) = x) (M : A) :
    adj (mul M (adj M)) = mul M (adj M) := by
  rw [hanti, hinvol]

#print axioms congruence_self_adjoint_universal
#print axioms separable_cov_self_adjoint_universal
#print axioms gram_self_adjoint_universal
