# Cycle #421 — OpenAI Family 381 (Paper 3): A Smoothly Knotted Two-Sphere with Infinite Cyclic Knot Group (`openai/math` Commit `231fff3d`)

- **Paper:** *A smoothly knotted two-sphere with infinite cyclic knot group* (OpenAI, Dec 4–5, 2026, `openai/math` Family 381 #3 of 6)
- **Domain / Scope:** `math.GT` (`OV=0` untouched target)
- **Core Result (`Theorem thm:knot`, `thm:covers`):** Disproves the smooth unknotting conjecture for $2$-knots (Kirby Problem 1.55(A)): constructs a smooth $2$-sphere $K \subset S^4$ topologically ambiently isotopic to the equator ($\pi_1(S^4 \setminus K) \cong \mathbb{Z}$) that bounds no smooth $3$-ball. Ordinary surgery yields an exotic $Y \simeq_{\mathrm{top}} S^1 \times S^3$ not diffeomorphic to $(S^1 \times S^3)\#\Sigma$ for any homotopy $4$-sphere $\Sigma$, every finite cover $Y_n, E_n, X_n$ is exotic, and universal covers $\widetilde{Y}, \widetilde{X}$ give an exotic $S^3 \times \mathbb{R}$ and exotic $\mathbb{R}^4$ with nontrivial deck actions.

## Verified Algebraic & Topological Mechanisms
1. **Figure-Eight Wirtinger–Riley Trace Formula (`Eq. eq:figeight-pin`):**
   - Verified over $\mathrm{SL}_2(\mathbb{Q})$ across four equal-trace pairs ($b \in \{3, 4, 5/2, 0\}$) that $W = D^{-1} B D B^{-1}$ equals $(b^2 - p)BD - b(B + D) + (p^2 - p b^2 + 2 b^2 - 1)I$ identically and $BW - WD = f(b,p)(B - D)$ for $f(b,p) = p^2 - p - 1 + (2 - p)b^2$.
   - Proved universally in Lean that triangular degeneracies cannot satisfy $f(b,p)=0$ over $\mathbb{Z}$ ($f(b,2) = 1$, $f(b, b^2-2) = 5 - b^2 \ne 0$, and $p^2 - p - 1 \ne 0$).
2. **Cyclic Cover Connectivity & Engulfing Obstruction (`Lemma lem:nonengulfing`):**
   - Verified oriented intersection count $-1 + 1 + 1 = +1$ guaranteeing connected exceptional torus lifts in every $Y_n$, hyperbola degree rigidity ($ab=1 \implies \deg a = \deg b = 0$), and squared trace gap $t_j = (u_j + u_j^{-1})^2 = (u_j - u_j^{-1})^2 + 4 \ne 1$.

## Verification Summary
- Python verifier (`python -W error`, pure-stdlib zero-float): `verify_openai_smoothly_knotted_two_sphere.py` -> `OVERALL: ALL PASS` (`CERT_SHA256 = 0785af72968cf79bddaccae4690d39c2fdef4b8cefd7db460a7e9631fd23fc2c`)
- Lean 4.36.0 (`-DwarningAsError=true`): `OpenAiSmoothlyKnottedTwoSphere.lean` -> `20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`
