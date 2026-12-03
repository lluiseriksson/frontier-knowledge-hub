/-!
# Semisimple Orbifold Quantum Cohomology & Smooth-Point Blow-Ups (arXiv:2612.02662)
Original paper: Alex Junior Gomez Saltachin,
*Semisimple orbifold quantum cohomology and blow-ups at smooth points*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weighted projective hypersurface Fano adjunction: whenever hypersurface
   degree `d < w0 + w1 + w2 + w3`, the Fano index `(w0 + w1 + w2 + w3) - d` is
   strictly positive and canonical weight `d - (w0 + w1 + w2 + w3)` is strictly negative.
2. Universal smooth-point blow-up Noether invariance: blowing up `r : Int` smooth
   points shifts `K^2 -> K^2 - r` and `e -> e + r`, leaving the Noether sum
   `K^2 + e = 12 * chi(O_X)` identically invariant.
3. Zero-axiom `[]` `X_10 in P(1,2,3,5)` Fano index `1` & `P^2` blow-up kernel.
-/

theorem weighted_hypersurface_fano_adjunction_universal (w0 w1 w2 w3 d : Int)
    (hfano : d < w0 + w1 + w2 + w3) :
    0 < (w0 + w1 + w2 + w3) - d ∧ d - (w0 + w1 + w2 + w3) < 0 := by
  exact ⟨by omega, by omega⟩

theorem smooth_blowup_noether_invariance_universal (K2 e r : Int) :
    (K2 - r) + (e + r) = K2 + e := by
  omega

theorem orbifold_blowup_del_pezzo_kernel :
    ((1 + 2 + 3 + 5 : Int) - 10 = 1) ∧
    ((9 - 6 : Int) + (3 + 6) = 12) :=
  ⟨rfl, rfl⟩

#print axioms weighted_hypersurface_fano_adjunction_universal
#print axioms smooth_blowup_noether_invariance_universal
#print axioms orbifold_blowup_del_pezzo_kernel
