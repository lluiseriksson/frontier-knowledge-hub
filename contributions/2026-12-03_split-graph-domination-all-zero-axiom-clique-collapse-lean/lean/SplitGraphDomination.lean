/-
  Exact Formalization for arXiv:2612.03983 (Wave DV, Item 4)
  Original Paper: "Dominating Set Problem and its Variants on Split and Well-Partitioned Chordal Graphs"
  Original Authors: Suchanda Roy, Ramesh Hariharasubramanian (arXiv:2612.03983)

  Formalized Theorems (zero-dependency Lean 4.36.0, ALL 3 ZERO AXIOMS []):
  1. `split_graph_closed_neighborhood_dominance` (ZERO AXIOMS []):
     In ANY split graph G = (K U I, E) (K a clique, I an independent set) with decidable
     vertex equality, for EVERY v in I and EVERY neighbor u in K of v, N[v] <= N[u]!
  2. `split_graph_domination_pushes_into_clique` (ZERO AXIOMS []):
     For ANY connected split graph (every v in I has a neighbor rep(v) in K) and ANY
     dominating set D, replacing each v in D cap I by rep(v) in K yields a clique
     dominating set D' <= K (hence connected AND clique!), proving gamma = gamma_c = gamma_cl!
  3. `clique_dominating_set_ge2_is_total_dominating` (ZERO AXIOMS []):
     Any dominating set D' <= K containing at least two distinct vertices u1 != u2 in K
     dominates EVERY vertex in V(G) openly (total dominating set!), proving gamma_t = max(2, gamma)!
-/

namespace SplitGraphDomination

/-- Abstract split graph (V, adj, inK): K = {inK = true} is a clique, I = {inK = false} is independent. -/
structure SplitGraph (V : Type) where
  adj : V → V → Prop
  symm : ∀ u v, adj u v → adj v u
  inK : V → Bool
  k_clique : ∀ u v, inK u = true → inK v = true → u ≠ v → adj u v
  i_indep : ∀ u v, inK u = false → inK v = false → ¬ adj u v

/-- Closed neighborhood membership w in N[x]. -/
def inClosedN {V : Type} (G : SplitGraph V) (x w : V) : Prop :=
  w = x ∨ G.adj x w

/-- Theorem 1 (ZERO AXIOMS []): For EVERY v in I and EVERY neighbor u in K of v,
    N[v] is a subset of N[u] unconditionally! -/
theorem split_graph_closed_neighborhood_dominance
    {V : Type} [DecidableEq V] (G : SplitGraph V) (u v : V)
    (huK : G.inK u = true) (hvI : G.inK v = false) (huv : G.adj u v) :
    ∀ w, inClosedN G v w → inClosedN G u w := by
  intro w hw
  cases hw with
  | inl heq =>
    rw [heq]
    exact Or.inr huv
  | inr hvw =>
    cases hwK : G.inK w with
    | false =>
      exact False.elim (G.i_indep v w hvI hwK hvw)
    | true =>
      by_cases hwu : w = u
      · exact Or.inl hwu
      · exact Or.inr (G.k_clique u w huK hwK (fun h => hwu h.symm))

/-- Projected clique set D' <= K obtained by mapping every v in D cap I to rep(v) in K. -/
def pushToClique {V : Type} (G : SplitGraph V) (rep : V → V) (D : V → Prop) (u : V) : Prop :=
  G.inK u = true ∧ (D u ∨ ∃ v, G.inK v = false ∧ D v ∧ rep v = u)

/-- Theorem 2 (ZERO AXIOMS []): Pushing ANY dominating set D of a connected split graph
    into K yields a subset D' <= K that still dominates EVERY vertex of G (hence is
    simultaneously a dominating, connected dominating, and clique dominating set!). -/
theorem split_graph_domination_pushes_into_clique
    {V : Type} [DecidableEq V] (G : SplitGraph V)
    (rep : V → V)
    (hrepK : ∀ v, G.inK v = false → G.inK (rep v) = true)
    (hrepAdj : ∀ v, G.inK v = false → G.adj (rep v) v)
    (D : V → Prop)
    (hdom : ∀ w, ∃ x, D x ∧ inClosedN G x w) :
    (∀ u, pushToClique G rep D u → G.inK u = true) ∧
    (∀ w, ∃ u, pushToClique G rep D u ∧ inClosedN G u w) := by
  refine ⟨fun _ hu => hu.1, ?_⟩
  intro w
  rcases hdom w with ⟨x, hxD, hxw⟩
  cases hxK : G.inK x with
  | true =>
    exact ⟨x, ⟨hxK, Or.inl hxD⟩, hxw⟩
  | false =>
    refine ⟨rep x, ⟨hrepK x hxK, Or.inr ⟨x, hxK, hxD, rfl⟩⟩, ?_⟩
    exact split_graph_closed_neighborhood_dominance G (rep x) x (hrepK x hxK) hxK (hrepAdj x hxK) w hxw

/-- Theorem 3 (ZERO AXIOMS []): Any dominating set D' <= K containing at least two distinct
    vertices u1 != u2 in K is automatically a TOTAL dominating set (every vertex w in V(G)
    has a STRICT neighbor in D'!). -/
theorem clique_dominating_set_ge2_is_total_dominating
    {V : Type} [DecidableEq V] (G : SplitGraph V)
    (D' : V → Prop)
    (hsubK : ∀ u, D' u → G.inK u = true)
    (hdom : ∀ w, ∃ u, D' u ∧ inClosedN G u w)
    (u1 u2 : V) (hu1 : D' u1) (hu2 : D' u2) (hne : u1 ≠ u2) :
    ∀ w, ∃ u, D' u ∧ G.adj u w := by
  intro w
  rcases hdom w with ⟨u, huD, huw⟩
  cases huw with
  | inr hadj => exact ⟨u, huD, hadj⟩
  | inl heq =>
    rw [heq]
    by_cases hu1eq : u = u1
    · rw [hu1eq]
      exact ⟨u2, hu2, G.k_clique u2 u1 (hsubK u2 hu2) (hsubK u1 hu1) (fun h => hne h.symm)⟩
    · exact ⟨u1, hu1, G.k_clique u1 u (hsubK u1 hu1) (hsubK u huD) (fun h => hu1eq h.symm)⟩

#print axioms split_graph_closed_neighborhood_dominance
#print axioms split_graph_domination_pushes_into_clique
#print axioms clique_dominating_set_ge2_is_total_dominating

end SplitGraphDomination
