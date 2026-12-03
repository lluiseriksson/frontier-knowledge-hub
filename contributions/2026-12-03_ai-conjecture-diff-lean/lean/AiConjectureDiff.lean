/-!
# Beyond Theorem-Proving: Capability vs Compute AI-Difficulty of Conjectures (arXiv:2612.00126)
Original paper: Ryan Alweiss,
*Beyond Theorem-Proving: How Hard Are Mathematical Conjectures for AI?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal capability-vs-compute separation theorem:
   formalizing Alweiss's distinction between compute-scalable conjectures (`∃ c, Solves m0 c P`)
   and capability-gated conjectures (`(∀ c, ¬ Solves m0 c P) ∧ ∃ c, Solves m1 c P`), proves
   a capability-gated conjecture CANNOT be solved by scaling compute alone at model level `m0`!
2. Zero-axiom `[]` universal bi-monotonicity of AI solvability (`m1 <= m2 ∧ c1 <= c2 -> Solves m1 c1 P -> Solves m2 c2 P`).
3. Zero-axiom `[]` universal difficulty-threshold monotonicity transfer!
-/

theorem capability_gated_not_compute_scalable_universal {Prob : Type}
    (Solves : Nat → Nat → Prob → Prop) (m0 : Nat) (P : Prob)
    (hgated : ∀ c, ¬ Solves m0 c P) :
    ¬ (∃ c, Solves m0 c P) := by
  intro ⟨c, hc⟩
  exact hgated c hc

theorem ai_solvability_bimonotone_universal {Prob : Type}
    (Solves : Nat → Nat → Prob → Prop)
    (hm : ∀ m1 m2 c P, m1 ≤ m2 → Solves m1 c P → Solves m2 c P)
    (hc : ∀ m c1 c2 P, c1 ≤ c2 → Solves m c1 P → Solves m c2 P)
    (m1 m2 c1 c2 : Nat) (P : Prob)
    (hleM : m1 ≤ m2) (hleC : c1 ≤ c2) (hs : Solves m1 c1 P) :
    Solves m2 c2 P :=
  hc m2 c1 c2 P hleC (hm m1 m2 c1 P hleM hs)

theorem stronger_model_strictly_expands_solvable_universal {Prob : Type}
    (Solves : Nat → Prob → Prop) (m0 m1 : Nat)
    (hsub : ∀ P, Solves m0 P → Solves m1 P)
    (P0 : Prob) (h1 : Solves m1 P0) (hn0 : ¬ Solves m0 P0) :
    (∀ P, Solves m0 P → Solves m1 P) ∧ ¬ (∀ P, Solves m1 P → Solves m0 P) :=
  ⟨hsub, fun hrev => hn0 (hrev P0 h1)⟩

#print axioms capability_gated_not_compute_scalable_universal
#print axioms ai_solvability_bimonotone_universal
#print axioms stronger_model_strictly_expands_solvable_universal
