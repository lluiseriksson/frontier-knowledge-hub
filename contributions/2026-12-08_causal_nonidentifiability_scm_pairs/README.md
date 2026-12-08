# Proving Nonidentifiability in Causal Inference via Extended Elementary Constructions

- **arXiv ID:** `2612.11242` (`stat.ML`)
- **Author:** Juha Karvanen
- **Paper:** *Proving Nonidentifiability in Causal Inference and Missing Data Problems by Extending Elementary Constructions*
- **Corpus Coordinates:** Batch 253 (`#1974`), `SW=19981`, `CN=18485`

## Summary of Verified Results

1. **Exact Two-SCM Observational-Equivalence / Interventional-Separation Witness (`cor:twomodels`):**
   Pure-`Fraction` construction of finite structural causal model pairs $(\mathcal M_1, \mathcal M_2)$ over the same Markovian DAG verifies identical strictly positive joint observational laws $P^{\mathcal M_1}(V) = P^{\mathcal M_2}(V) > 0$ (matched marginal and missing-data marginals) paired with strictly separated causal interventions $P^{\mathcal M_1}(A_Q \mid \operatorname{do}(B_Q), C_Q) \ne P^{\mathcal M_2}(A_Q \mid \operatorname{do}(B_Q), C_Q)$, certifying nonidentifiability from $(\mathcal G, \mathcal I)$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/CausalNonidentifiabilityScmPairs.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for observational law equality, interventional total-variation separation gaps, simplex positivity invariance, conditioning normalization, and DAG edge extensions.

## Verification

- Python (`python -W error verify_causal_nonidentifiability_scm_pairs.py`): zero-float exact rational SCM witness verification.
- Lean 4.36.0 (`lean/CausalNonidentifiabilityScmPairs.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
