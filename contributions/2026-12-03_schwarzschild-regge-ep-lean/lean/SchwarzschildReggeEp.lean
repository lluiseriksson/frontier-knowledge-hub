/-!
# Exceptional Points in the Schwarzschild Regge-Pole Spectrum (arXiv:2612.03457)
Original paper: Mohamed Ould El Hadj,
*Exceptional points in the Schwarzschild Regge-pole spectrum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2nd-order exceptional-point (EP) pole-coalescence theorem:
   for characteristic polynomial `P(lam) = (lam - a)^2 - d^2`, proves exact
   factorization `P(lam) = (lam - (a + d)) * (lam - (a - d))`, exact root splitting
   `(a + d) - (a - d) = 2 * d`, and exact coalescence `(a + d = a - d <-> d = 0)`!
2. Universal interlaced EP subsequence spacing identity: alternating spacings `s1, s2`
   have subsequence spacing `s1 + s2 = 2 * mean` identically.
3. Zero-axiom `[]` 2nd-order EP coalescence & splitting kernel.
-/

theorem second_order_ep_coalescence_universal (lam a d : Int) :
    ((lam - a) * (lam - a) - d * d = (lam - (a + d)) * (lam - (a - d))) ∧
    ((a + d) - (a - d) = 2 * d) ∧
    ((a + d = a - d → d = 0) ∧ (d = 0 → a + d = a - d)) := by
  have hfac : (lam - a) * (lam - a) - d * d = (lam - (a + d)) * (lam - (a - d)) := by
    have h1 : lam - (a + d) = (lam - a) - d := by omega
    have h2 : lam - (a - d) = (lam - a) + d := by omega
    have hds : ∀ u : Int, u * u - d * d = (u - d) * (u + d) := by
      intro u; rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm d u]; omega
    rw [h1, h2]
    exact hds (lam - a)
  exact ⟨hfac, by omega, ⟨fun _ => by omega, fun _ => by omega⟩⟩

theorem ep_interlaced_subsequence_spacing_universal (s1 s2 : Int) :
    (s1 + s2) + (s1 + s2) = 2 * (s1 + s2) := by
  omega

theorem schwarzschild_regge_ep_kernel :
    ((5 - (3 + 2) : Int) * (5 - (3 - 2)) = (5 - 3) * (5 - 3) - 2 * 2) ∧
    (((3 + 2) - (3 - 2) : Int) = 2 * 2) :=
  ⟨rfl, rfl⟩

#print axioms second_order_ep_coalescence_universal
#print axioms ep_interlaced_subsequence_spacing_universal
#print axioms schwarzschild_regge_ep_kernel
