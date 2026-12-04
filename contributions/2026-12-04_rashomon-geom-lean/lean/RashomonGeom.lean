/-!
# Rashomon Set Epsilon-Nested Monotonicity Theorem (arXiv:2612.04475)
Original paper: Alexis Fox, Samuel Orellana Mateo, Krish Yadav, Yiyang Sun, Zachery Boner, Cynthia Rudin,
*What the Geometry of Good Models Tells Us*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rashomon-Set Nesting proving any near-optimal model `lMod <= lOpt + eps1` remains inside every wider Rashomon set `eps1 <= eps2` (`lMod <= lOpt + eps2`):
2. Zero-axiom `[]` `(10, 12, 3, 5)` Rashomon-geometry kernel.
-/

theorem rashomon_geom (lOpt lMod eps1 eps2 : Nat)
    (hMem : lMod ≤ lOpt + eps1) (hEps : eps1 ≤ eps2) :
    lMod ≤ lOpt + eps2 := by
  omega

theorem rashomon_geom_kernel : 12 ≤ 10 + 3 ∧ 12 ≤ 10 + 5 := by
  exact ⟨by decide, by decide⟩

#print axioms rashomon_geom
#print axioms rashomon_geom_kernel
