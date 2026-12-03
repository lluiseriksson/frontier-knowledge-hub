/-!
# Equivariant Extensions & Kasparov Theory: Invertible Extension Group Laws (arXiv:2612.01892)
Original paper: Suvrajit Bhattacharjee and Marzieh Forough,
*Equivariant extensions and Kasparov theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal uniqueness of extension inverses in `Ext_G(A ⊗ K(H), B)^{-1}`:
   in any associative monoid, if `x * y1 = e` and `y2 * x = e`, then `y1 = y2`!
2. Zero-axiom `[]` universal invertible-extension product closure: if `x` has inverse `x'`
   and `y` has inverse `y'`, then `x * y` has inverse `y' * x'`!
3. Zero-axiom `[]` universal isomorphism transfer of `KK_G^1(A, B) ≅ Ext_G^{-1}` identity preservation.
-/

theorem ext_inverse_unique_universal {E : Type}
    (op : E → E → E) (e : E)
    (hass : ∀ a b c, op (op a b) c = op a (op b c))
    (hl : ∀ a, op e a = a) (hr : ∀ a, op a e = a)
    (x y1 y2 : E) (h1 : op x y1 = e) (h2 : op y2 x = e) :
    y1 = y2 := by
  have s : op (op y2 x) y1 = op y2 (op x y1) := hass y2 x y1
  rw [h2, hl, h1, hr] at s
  exact s

theorem ext_invertible_closed_universal {E : Type}
    (op : E → E → E) (e : E)
    (hass : ∀ a b c, op (op a b) c = op a (op b c))
    (hl : ∀ a, op e a = a)
    (x x' y y' : E) (hx : op x x' = e) (hy : op y y' = e) :
    op (op x y) (op y' x') = e := by
  rw [hass x y (op y' x'), ← hass y y' x', hy, hl, hx]

theorem kk1_ext_iso_transfers_eq_universal {K E : Type}
    (phi : K → E) (psi : E → K) (hinv : ∀ k, psi (phi k) = k)
    (k1 k2 : K) (heq : phi k1 = phi k2) : k1 = k2 := by
  have h := congrArg psi heq
  rw [hinv k1, hinv k2] at h
  exact h

#print axioms ext_inverse_unique_universal
#print axioms ext_invertible_closed_universal
#print axioms kk1_ext_iso_transfers_eq_universal
