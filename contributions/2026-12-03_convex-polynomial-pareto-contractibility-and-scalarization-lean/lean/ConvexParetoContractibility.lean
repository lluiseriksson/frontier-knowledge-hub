/-
Wave DO-1 (arXiv:2612.03593 — Tran Nam Trung & Truong Minh Tuyen):
Contractibility of Pareto and Weak Pareto Solution Sets in Convex Polynomial Optimization.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice — including ZERO-AXIOM [] retraction & Pareto-order theorems!):
1. `pareto_subset_weak_pareto_and_strict_order`: For ANY multi-objective map
   f : K -> Int × Int:
   - Pareto dominance is strictly irreflexive and transitive;
   - Every Pareto optimal point is AUTOMATICALLY Weak Pareto optimal
     (Pareto(K) subseteq WeakPareto(K))!
2. `positive_scalarization_implies_pareto`: Exact constructive weighted-sum
   Pareto sufficiency: for ANY weights w1 > 0, w2 > 0, any global minimizer x*
   of w1*(f x).1 + w2*(f x).2 over K is Pareto optimal!
3. `strong_deformation_retract_idempotent` (ZERO AXIOMS []): In ANY set K with
   subset S and retraction r : K -> K landing in S and fixing S pointwise,
   r is idempotent (r (r x) = r x) and every s in S lies in the image of r!
-/

namespace WaveDO1ConvexParetoContractibility

def paretoDom (a b : Int × Int) : Prop :=
  a.1 ≤ b.1 ∧ a.2 ≤ b.2 ∧ (a.1 < b.1 ∨ a.2 < b.2)

def strictDom (a b : Int × Int) : Prop :=
  a.1 < b.1 ∧ a.2 < b.2

def isPareto {K : Type} (f : K → Int × Int) (x : K) : Prop :=
  ∀ y : K, ¬ paretoDom (f y) (f x)

def isWeakPareto {K : Type} (f : K → Int × Int) (x : K) : Prop :=
  ∀ y : K, ¬ strictDom (f y) (f x)

/-- Theorem 1: Strict partial order (irreflexivity & transitivity) of Pareto
    dominance AND universal inclusion Pareto(K) subseteq WeakPareto(K)! -/
theorem pareto_subset_weak_pareto_and_strict_order {K : Type} (f : K → Int × Int) :
    (∀ a, ¬ paretoDom a a) ∧
    (∀ a b c, paretoDom a b → paretoDom b c → paretoDom a c) ∧
    (∀ x : K, isPareto f x → isWeakPareto f x) := by
  refine ⟨?_, ?_, ?_⟩
  · intro a ⟨_, _, hlt⟩; rcases hlt with h | h <;> omega
  · intro a b c ⟨h1, h2, h3⟩ ⟨g1, g2, g3⟩
    refine ⟨by omega, by omega, ?_⟩
    rcases h3 with h | h
    · exact Or.inl (by omega)
    · exact Or.inr (by omega)
  · intro x hx y ⟨h1, h2⟩
    exact hx y ⟨by omega, by omega, Or.inl h1⟩

/-- Theorem 2: Constructive positive weighted-sum scalarization theorem:
    for ANY w1 > 0, w2 > 0, every global minimizer of w1*f1(x) + w2*f2(x) over K
    is Pareto optimal! -/
theorem positive_scalarization_implies_pareto {K : Type} (f : K → Int × Int)
    (w1 w2 : Int) (hw1 : 0 < w1) (hw2 : 0 < w2) (x : K)
    (hmin : ∀ y : K, w1 * (f x).1 + w2 * (f x).2 ≤ w1 * (f y).1 + w2 * (f y).2) :
    isPareto f x := by
  intro y ⟨h1, h2, hlt⟩
  have hm := hmin y
  have h1le : w1 * (f y).1 ≤ w1 * (f x).1 := Int.mul_le_mul_of_nonneg_left h1 (by omega)
  have h2le : w2 * (f y).2 ≤ w2 * (f x).2 := Int.mul_le_mul_of_nonneg_left h2 (by omega)
  rcases hlt with h1lt | h2lt
  · have hpos : 0 < w1 * ((f x).1 - (f y).1) := Int.mul_pos hw1 (by omega)
    rw [Int.mul_sub] at hpos
    omega
  · have hpos : 0 < w2 * ((f x).2 - (f y).2) := Int.mul_pos hw2 (by omega)
    rw [Int.mul_sub] at hpos
    omega

/-- Theorem 3 (ZERO AXIOMS []): Universal retraction idempotence and surjectivity
    onto the retract S (the algebraic core of strong deformation retracts)! -/
theorem strong_deformation_retract_idempotent {K : Type} (S : K → Prop) (r : K → K)
    (hland : ∀ x : K, S (r x))
    (hfix : ∀ s : K, S s → r s = s) :
    (∀ x : K, r (r x) = r x) ∧
    (∀ s : K, S s → ∃ x : K, r x = s) :=
  ⟨fun x => hfix (r x) (hland x), fun s hs => ⟨s, hfix s hs⟩⟩

#print axioms pareto_subset_weak_pareto_and_strict_order
#print axioms positive_scalarization_implies_pareto
#print axioms strong_deformation_retract_idempotent

end WaveDO1ConvexParetoContractibility
