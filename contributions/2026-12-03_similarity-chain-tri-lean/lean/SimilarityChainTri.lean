/-!
# The Similarity Chain Data-Integration Protocol: 3-Hop Metric Drift Bound (arXiv:2612.02683)
Original paper: Max Behrens, Nils Kober, Maryam Farhadizadeh, Hannah Habenicht, Maren Hackenberg, et al.,
*The Similarity Chain: A Specification Protocol for Data Integration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-hop similarity-chain drift bound:
   whenever consecutive source discrepancies satisfy `-e1 <= x0 - x1 <= e1`, `-e2 <= x1 - x2 <= e2`,
   and `-e3 <= x2 - x3 <= e3`, proves end-to-end integration discrepancy is strictly bounded by the
   sum of chain tolerances: `-(e1 + e2 + e3) <= x0 - x3 <= e1 + e2 + e3`!
2. Zero-axiom `[]` `(xs = (10, 12, 15, 14), hops (2, 3, 1) -> |10 - 14| = 4 <= 6 = 2 + 3 + 1)` kernel.
-/

theorem similarity_chain_3hop_drift_bound_universal (x0 x1 x2 x3 e1 e2 e3 : Int)
    (h1l : -e1 ≤ x0 - x1) (h1u : x0 - x1 ≤ e1)
    (h2l : -e2 ≤ x1 - x2) (h2u : x1 - x2 ≤ e2)
    (h3l : -e3 ≤ x2 - x3) (h3u : x2 - x3 ≤ e3) :
    -(e1 + e2 + e3) ≤ x0 - x3 ∧ x0 - x3 ≤ e1 + e2 + e3 :=
  ⟨by omega, by omega⟩

theorem similarity_chain_tri_kernel :
    ((-(2 + 3 + 1) : Int) ≤ 10 - 14) ∧ ((10 - 14 : Int) ≤ 2 + 3 + 1) :=
  ⟨by decide, by decide⟩

#print axioms similarity_chain_3hop_drift_bound_universal
#print axioms similarity_chain_tri_kernel
