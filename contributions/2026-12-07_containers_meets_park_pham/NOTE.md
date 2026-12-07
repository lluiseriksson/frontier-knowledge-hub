# Cycle #1339 — Containers Meets Park–Pham

- **Source:** [arXiv:2612.07914](https://arxiv.org/abs/2612.07914) (`math.CO`)
- **Authors:** Marcelo Campos, Xinbu Cheng
- **Scope:** Exact rational (`fractions.Fraction`, zero float) verification of hypergraph cover weights $w_q(\mathcal{G}) = \sum_{E \in \mathcal{G}} q^{|E|}$, downward-closed independent set families $\mathcal{I}(\mathcal{H})$, small-fingerprint containers $f(I) \subseteq I \subseteq g(f(I))$, exact $\Pr(V_q \in \mathcal{I}(\mathcal{H}))$ probability polynomials on finite $r$-bounded hypergraphs, and 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_containers_meets_park_pham.py`](verify_containers_meets_park_pham.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ContainersMeetsParkPham.lean`](lean/ContainersMeetsParkPham.lean)
