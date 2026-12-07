# arXiv:2612.06466 (`math.GT`, `math.CO`, `math.CV`) — Hyperelliptic Loci in Higher Genus: Platonic Bipyramids & Closed Forms

- **Title:** Hyperelliptic Loci in Higher Genus: A General Theory, the Platonic Bipyramids, and Closed Forms
- **Author:** Armando Rodado Amaris
- **arXiv ID:** `2612.06466`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Platonic Equilateral Realizations (`prop:equilateral`):** Gluing equilateral hyperbolic triangles of angle $\pi/d$ along the octahedron ($d=4$) and icosahedron ($d=5$) realizes the uniform point $x \equiv 1/d$ with side lengths $\cosh \ell = \frac{\cos(\pi/d)}{1-\cos(\pi/d)}$ equal to $1+\sqrt{2}$ ($d=4$) and $2+\sqrt{5}$ ($d=5$).
2. **$2g$-Gonal Bipyramid Triangulations (`def:bipyramid`):** For every $g \ge 2$, the bipyramid $T_g$ in $\mathcal{T}_g$ has $2g$ rim vertices of degree $4$, $2$ hub vertices of degree $2g$, $6g$ edges, and $4g$ triangles $H_k r_i r_{i+1}$ ($T_2$ = octahedron), dual to the $2g$-gonal prism $P_g$ ($4g$ degree-$3$ vertices, $2g+2$ faces).
3. **Closed-Form Hyperbolic Realization (`thm:closedform`):** Gluing $4g$ isosceles hyperbolic triangles with apex angle $\alpha = \pi/(2g)$ and base angles $\pi/4$ realizes $T_g$ with edge lengths $\cosh \ell_1 = \cot(\pi/(4g))$ (hub–rim) and $\cosh \ell_2 = 1 + 2\cos(\pi/(2g))$ (rim), specializing at $g=3$ to $\cosh \ell_1 = 2+\sqrt{3}$ and $\cosh \ell_2 = 1+\sqrt{3}$ and total cone angle $\pi$ at every hub and rim vertex.

## Verification Artifacts
- Exact Python verifier: `verify_hyperelliptic_loci_platonic_bipyramids.py` (pure stdlib zero-float verification of Euler characteristic $V-E+F=2$ and degree sums for all $T_g$ and dual prisms $P_g$, vertex angle sums $= \pi$ in exact rational multiples of $\pi$, triangle hyperbolic angle defect condition, and exact minimal polynomials in $\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})$ for $\cosh \ell_1, \cosh \ell_2$).
- Formal Lean 4.36.0 module: `lean/HyperellipticLociBipyramids.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
