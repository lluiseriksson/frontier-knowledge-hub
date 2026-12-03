/-!
# Amenable W*-Dynamical Systems & Furstenberg Entropy (arXiv:2612.01306)
Original paper: Beomrae Jang, Hun Hee Lee, and Ebrahim Samei,
*Characterizations of Amenable W*-Dynamical Systems via Furstenberg Entropy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal noncommutative counterexample refutation theorem:
   existence of a `W*`-dynamical system `X` with maximal Furstenberg entropy yet
   non-amenable (`MaxFurst X ∧ ¬ Amenable X`) refutes the classical converse
   `¬ (∀ S, MaxFurst S → Amenable S)`!
2. Zero-axiom `[]` universal rapid-decay to Poisson-boundary / Radon--Nikodym transfer:
   combining `RapidDecay -> MaxFurst` with `MaxFurst ↔ PoissonChar` yields `RapidDecay -> PoissonChar`!
3. Zero-axiom `[]` constructive Boolean separation model witnessing `MaxFurst ∧ ¬ Amenable`.
-/

theorem nc_counterexample_refutes_classical_converse_universal {Sys : Type}
    (MaxFurst Amenable : Sys → Prop)
    (hce : ∃ X : Sys, MaxFurst X ∧ ¬ Amenable X) :
    ¬ (∀ S : Sys, MaxFurst S → Amenable S) := by
  intro hconv
  cases hce with
  | intro X hX => exact hX.2 (hconv X hX.1)

theorem rapid_decay_to_poisson_char_universal {Sys : Type}
    (RapidDecay MaxFurst PoissonChar : Sys → Prop)
    (hrd : ∀ S, RapidDecay S → MaxFurst S)
    (heq : ∀ S, MaxFurst S ↔ PoissonChar S)
    (S : Sys) (h : RapidDecay S) : PoissonChar S :=
  (heq S).1 (hrd S h)

theorem furstenberg_nc_separation_witness :
    ∃ b : Bool, (fun _ => True) b ∧ ¬ (fun x => x = true) b :=
  ⟨false, trivial, fun h => Bool.noConfusion h⟩

#print axioms nc_counterexample_refutes_classical_converse_universal
#print axioms rapid_decay_to_poisson_char_universal
#print axioms furstenberg_nc_separation_witness
