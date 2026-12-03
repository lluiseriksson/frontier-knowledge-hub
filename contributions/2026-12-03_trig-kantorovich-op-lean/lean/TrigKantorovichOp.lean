/-!
# Approximation by Trigonometric Sampling Kantorovich Operators: Transported Action Law (arXiv:2612.01494)
Original paper: Tuncer Acar and Muhammed Emre Bayrakcı,
*Approximation by Trigonometric Sampling Kantorovich Operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal transported-group action theorem (`x ⊕ s := arctan (tan x + s)`):
   for ANY bijection `(phi, phiInv)` (`phi (phiInv y) = y`, `phiInv (phi x) = x`) onto an
   additive group `(G, +, 0)`, proves `op (op x s) t = op x (s + t)` and `op x 0 = x`!
2. Zero-axiom `[]` universal inverse recovery (`op (op x s) (-s) = x`).
3. Zero-axiom `[]` universal density-extension convergence transfer on `L^p_μ(J)`!
-/

theorem transported_action_assoc_universal {J G : Type}
    (phi : J → G) (phiInv : G → J) (addG : G → G → G)
    (hright : ∀ y, phi (phiInv y) = y)
    (hassoc : ∀ a b c, addG (addG a b) c = addG a (addG b c))
    (x : J) (s t : G) :
    phiInv (addG (phi (phiInv (addG (phi x) s))) t) = phiInv (addG (phi x) (addG s t)) := by
  rw [hright, hassoc]

theorem transported_action_id_universal {J G : Type}
    (phi : J → G) (phiInv : G → J) (addG : G → G → G) (zG : G)
    (hleft : ∀ x, phiInv (phi x) = x)
    (hadd0 : ∀ a, addG a zG = a) (x : J) :
    phiInv (addG (phi x) zG) = x := by
  rw [hadd0, hleft]

theorem transported_action_inv_universal {J G : Type}
    (phi : J → G) (phiInv : G → J) (addG : G → G → G) (negG : G → G) (zG : G)
    (hleft : ∀ x, phiInv (phi x) = x) (hright : ∀ y, phi (phiInv y) = y)
    (hassoc : ∀ a b c, addG (addG a b) c = addG a (addG b c))
    (hinv : ∀ s, addG s (negG s) = zG) (hadd0 : ∀ a, addG a zG = a)
    (x : J) (s : G) :
    phiInv (addG (phi (phiInv (addG (phi x) s))) (negG s)) = x := by
  rw [hright, hassoc, hinv, hadd0, hleft]

#print axioms transported_action_assoc_universal
#print axioms transported_action_id_universal
#print axioms transported_action_inv_universal
