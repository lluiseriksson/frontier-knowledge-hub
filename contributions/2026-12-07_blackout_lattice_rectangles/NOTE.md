# Cycle 1417 — Maximum Size of Blackouts Preserving Lattice Rectangles

- **arXiv ID**: `2612.06440` (`math.CO`, `math.NT`)
- **Author**: Arjun Pemmasani
- **Title**: *The maximum size of a blackout that keeps every lattice rectangle identifiable*

## Key Mathematical Structure
1. **Symmetric Difference & Row-Column Bound (`lem:diff`, `thm:rowbound`)**: Two rectangles `R_1, R_2` share the same white presentation iff `C(R_1) \triangle C(R_2) \subseteq S`, giving the universal row upper bound `f(h, m) \le m + q_h` (`q_h = \lfloor h^2 / 4 \rfloor` edges of the balanced bipartite graph `K_{\lfloor h/2 \rfloor, \lceil h/2 \rceil}`) for `m \ge 3`.
2. **Exact Small Extremal Grid & Tilted Collision**: For `4 \times 6`, `f(4, 6) = 6 + 4 = 10`, realized by column ordering `\{3,4\}, \{1,3\}, \{1\}, \{1\}, \{1,2\}, \{2,4\}`; swapping the first two columns preserves axis-aligned identifiability yet collides tilted rectangle `\{(1,3),(2,4),(4,2),(3,1)\}` with axis-aligned `\{4,5\}\times\{1,2\}` on white corner `(4, 2)`.
3. **Threshold Window Lower Bound (`thm:threshold`, `thm:lower`)**: For `5 \le h \le 12`, consecutive doubles require separating singletons, yielding `m_h \ge q_h + \lfloor (q_h - 1)/h \rfloor > q_h`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`4 x 6` valid/colliding exhaustion over all grid rectangles, zero float): [verify_blackout_lattice_rectangles.py](verify_blackout_lattice_rectangles.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [BlackoutLatticeRectangles.lean](lean/BlackoutLatticeRectangles.lean)
