# Cycle #449 — *Sparse Polynomial Systems with many Positive Solutions from Bipartite Simplicial Complexes* (`arXiv:1510.05622`)

- **Authors:** Frédéric Bihan, Pierre-Jean Spaenlehauer
- **Domain:** `math.AG` / `math.CO`
- **OV Check:** `OV=0` (staged `..\papers\1510_05622\notes.tex`)

## Core Technical Results Audited & Verified (`Z` & `Q`, zero floats)
1. **Appendix A (`sec:system38` — 5 Variables, 5 Equations, 11 Monomials, 38+ Positive Solutions):**
   - Parsed the exact $5 \times 11$ rational matrix $C$ on the cyclic polytope $C(11, 5)$ with regular lifting $\nu(k) = k^6$, constructed all regular simplices and disjoint-pair simplices, and evaluated all $\binom{6}{5} = 6$ maximal $5 \times 5$ minors over pure $\mathbb{Q}$ verifying $\ge 38$ positively decorated 5-simplices!
2. **Example `ex:simcomp6` (2D Balanced Simplicial Complex $\Gamma$, 6 Triangles):**
   - Verified the convex supporting hyperplanes of $\nu = (0,0,0,3,5,10,2)$ across all 6 triangles, bipartite 2-colorability of the dual graph, and positive decoration of all 6 triangles by the coefficient matrix of $(f_1, f_2)$.
3. **Example `ex:C63` (Exact $3 \times 6$ Integer Matrix on $C(6, 3)$):**
   - Certified positive decoration of $\ge 5$ regular tetrahedra in $C(6, 3)$ via exact $3 \times 3$ minors.
4. **Proposition `prop:cyclicbipartite` & Table `table:compar` Generating Series (`d = 1..21`):**
   - Expanded both $G(X,Y) = \frac{1 + X + X^3 Y}{1 - X^2 - X^2 Y - X^4 Y}$ and the algebraic diagonal $D(Z) = \frac{1}{2}\bigl(\frac{1+Z}{\sqrt{1 - 6Z + Z^2}} - 1\bigr)$ over $\mathbb{Z}[[X,Y]]$ / $\mathbb{Q}[[Z]]$, matching all 11 entries `[2, 8, 38, 192, 1002, 5336, 28814, 157184, 864146, 4780008, 26572086]` identically.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_bipartite_fewnomial_complexes.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `BipartiteFewnomialComplexes.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
