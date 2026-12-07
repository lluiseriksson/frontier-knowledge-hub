# Cycle #1345 — Lattice Analogues of Vertex Colouring: From Hypergraphs to Rank-Metric Codes

- **Source:** [arXiv:2612.06942](https://arxiv.org/abs/2612.06942) (`math.CO` / `cs.IT`)
- **Author:** Koji Imamura
- **Scope:** Exact finite-field rank & lattice verification of difference-space map $\mathrm{Diff}_{\mathbb{F},V} \colon \Pi(V) \to \mathcal{L}_{\mathbb{F}}(\mathrm{ZeroSum})$, injectivity and join-preservation across Bell$(4) = 15$ partitions over $\mathbb{F}_2$ and $\mathbb{F}_3$, integral polymatroid closure $\xi^{\mathrm{R}}\xi(X) = \mathrm{cl}_{\mathcal{P}}(X)$ (`lem:polymatroid-closure`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_polymatroid_colouring_diff_spaces.py`](verify_polymatroid_colouring_diff_spaces.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PolymatroidColouringDiffSpaces.lean`](lean/PolymatroidColouringDiffSpaces.lean)
