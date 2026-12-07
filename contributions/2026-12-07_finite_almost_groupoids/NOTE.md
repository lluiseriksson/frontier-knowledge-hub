# Cycle #1346 — On Finite Almost Groupoids

- **Source:** [arXiv:2612.06957](https://arxiv.org/abs/2612.06957) (`math.GR`)
- **Author:** Gheorghe Ivan
- **Scope:** Exhaustive finite-algebra verification of Propositions 1–4 across disjoint cyclic unions, finite pair groupoids, and mixed $S_3 \sqcup \mathbb{Z}_4$ coproducts: unit/source/target laws ($\theta(u)=u$, $u\cdot u=u$, $\theta(xy)=\theta(x)$, $\theta(x^{-1})=\theta(x)$), isotropy fibers $G(u) = \theta^{-1}(u)$, normal almost subgroupoid $Is(G)$, and coproduct congruence, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_finite_almost_groupoids.py`](verify_finite_almost_groupoids.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`FiniteAlmostGroupoids.lean`](lean/FiniteAlmostGroupoids.lean)
