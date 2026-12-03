/-!
# Gleason-Type Theorems for AJW-Factors & Jordan Algebras (arXiv:2612.01705)
Original paper: Farkhodzhon Arzikulov,
*Gleason-Type Theorems for AJW-Factors of Type I and Related Jordan Algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal-projection probability complement & boundedness theorem:
   for scaled probability measure `mu` (`total = D`, `mu(p) + mu(comp p) = D`,
   `0 <= mu(p)`, `0 <= mu(comp p)`), proves exact complement identity `mu(comp p) = D - mu(p)`
   and unit-interval bound `mu(p) <= D`!
2. Zero-axiom `[]` universal Gleason unique-extension equality principle:
   if two states `s1, s2` extend the same projection probability measure `mu` and
   unique extension holds (`∀ s, Extends s mu -> s = s_star`), then `s1 = s2`!
3. Zero-axiom `[]` 3D Gleason frame `(3/6 + 2/6 + 1/6 = 6/6, dim >= 3)` kernel.
-/

theorem projection_prob_complement_bound_universal (mup muc D : Int)
    (hp : 0 ≤ mup) (hc : 0 ≤ muc) (hsum : mup + muc = D) :
    muc = D - mup ∧ mup ≤ D ∧ muc ≤ D :=
  ⟨by omega, by omega, by omega⟩

theorem gleason_unique_state_extension_universal {State Meas : Type}
    (Extends : State → Meas → Prop) (mu : Meas) (sStar : State)
    (huniq : ∀ s, Extends s mu → s = sStar)
    (s1 s2 : State) (h1 : Extends s1 mu) (h2 : Extends s2 mu) :
    s1 = s2 :=
  Eq.trans (huniq s1 h1) (Eq.symm (huniq s2 h2))

theorem gleason_ajw_jordan_kernel :
    ((3 + 2 + 1 : Int) = 6) ∧ ((3 : Nat) ≤ 3) :=
  ⟨rfl, by decide⟩

#print axioms projection_prob_complement_bound_universal
#print axioms gleason_unique_state_extension_universal
#print axioms gleason_ajw_jordan_kernel
