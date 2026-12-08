# Towards Type-Theoretic Inquisitive Logic (arXiv:2612.08081)

- **Source:** arXiv:2612.08081 (*Towards Type-Theoretic Inquisitive Logic: A Common Semantic Framework for Classical and Constructive Reasoning*)
- **Python verifier:** [verify_type_theoretic_inquisitive_logic.py](verify_type_theoretic_inquisitive_logic.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [TypeTheoreticInquisitiveLogic.lean](lean/TypeTheoreticInquisitiveLogic.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Unifies constructive resolution sets $\mathcal{R}_e(\varphi)$ and classical Church propositions inside an intensional type-theoretic semantics over possible worlds $\mathbb{W}$.
2. Verifies Proposition `p:aesp-bpp-cup`: empty-set support (`(a)`), downward persistence (`(b)`), union closure for declarative formulas (`(c)`), and explicit failure of union closure for polar questions `?p`.
3. Recovers all support clauses (`t:supportrcovered`), including implication realizer correspondence $S \cap \mathsf{info}(r) \subseteq \mathsf{info}(f(r))$ and $\neg\varphi \equiv (\varphi \to \bot)$.
