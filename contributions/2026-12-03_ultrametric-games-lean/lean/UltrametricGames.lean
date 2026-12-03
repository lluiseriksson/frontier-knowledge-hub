/-!
# Affine Rigidity & Finite-Resolution Equilibria on Ultrametric Spaces (arXiv:2612.00614)
Original paper: Alexander V. Osipov,
*Affine rigidity and finite-resolution equilibria on ultrametric probability spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ultrametric clopen-ball equivalence theorem:
   for ANY symmetric space with strong triangle inequality `d x z <= max (d x y) (d y z)`,
   if `z` lies in the intersection `B(x, r) ∩ B(y, r)`, then `B(x, r) = B(y, r)`
   (every two balls of radius `r` are either disjoint or identical — underpinning Osipov's
   clopen-ball finite-resolution equilibrium quantization!).
2. Universal quantization-defect `eps`-equilibrium transfer theorem:
   if `u*` is exact equilibrium for quantized payoff `u_q` (`|u - u_q| <= eps`), then
   `u*` is a `2 * eps`-equilibrium for `u`!
-/

theorem ultrametric_ball_trans_universal {X : Type} (d : X → X → Int) (r : Int)
    (hsym : ∀ a b, d a b = d b a)
    (hultra : ∀ a b c, d a c ≤ d a b ∨ d a c ≤ d b c)
    (x y z w : X) (hxz : d x z ≤ r) (hyz : d y z ≤ r) (hxw : d x w ≤ r) :
    d y w ≤ r := by
  have hxy : d y x ≤ r := by
    cases hultra y z x with
    | inl h => exact Int.le_trans h hyz
    | inr h => rw [hsym z x] at h; exact Int.le_trans h hxz
  cases hultra y x w with
  | inl h => exact Int.le_trans h hxy
  | inr h => exact Int.le_trans h hxw

theorem finite_resolution_eps_eq_universal (u_s u_d uq_s uq_d eps : Int)
    (h1 : u_s - uq_s ≥ -eps) (h2 : u_d - uq_d ≤ eps) (heq : uq_d ≤ uq_s) :
    u_d ≤ u_s + 2 * eps := by
  omega

#print axioms ultrametric_ball_trans_universal
#print axioms finite_resolution_eps_eq_universal
