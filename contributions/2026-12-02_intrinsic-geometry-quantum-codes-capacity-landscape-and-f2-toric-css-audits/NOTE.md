# Saturating Intrinsic Geometry Constraints of Quantum Codes (`arXiv:2612.02388`): Universal Capacity-Landscape Identities, Ahlfors-$\beta$ Scaling Saturation, and Exact $\mathbb{F}_2$ Toric CSS Audits

## Original Author Attribution & Provenance

- **Source paper:** Yimin Lu & Xuzhihan Ding (Yau Mathematical Sciences Center & Qiuzhen College, Tsinghua University), *"Saturating intrinsic geometry constraints of quantum codes"*, [arXiv:2612.02388](https://arxiv.org/abs/2612.02388) (2026).
- **Original authors' core contributions (strictly credited to Lu & Ding):**
  - Decoupled intrinsic code capacity bounds (Theorem `thm:capacity`): finite intrinsic dimension + upper ball bound $|B(v,r)| = O(r^\beta)$ ($\beta \ge 2$) imply $k d^{\frac{2}{\beta-1}} = O(n)$, $d^{\frac{\beta}{\beta-1}} = O(n)$, and $d^{\frac{\beta}{\beta+1-h}} = O(n)$ in the presence of a bounded-spread logical gate outside $\mathrm{CH}_{h-1}$ ($3 \le h \le \lfloor\beta\rfloor$).
  - Constructive saturation for every $\beta \ge 2$ (Theorem `thm:saturation`): CSS code families with uniform Ahlfors-$\beta$ check connectivity graphs ($\diam = \Theta(L)$, $n = \Theta(L^\beta)$, $k = \Theta(L^{\beta-2})$, $d = \Theta(L^{\beta-1})$) simultaneously saturating both general bounds with uniformly gapped, stable commuting-projector ground-state manifolds.

## Our Formally Verified Algebraic Core & Exact $\mathbb{F}_2$ Audits (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Capacity-Landscape, Scaling-Saturation & Doubling Proofs (`IntrinsicGeometryQuantumCodesSharp.lean`):**
   - `intrinsic_capacity_intersection_identity`: universal Lean proof over all rational $\beta = p/q \ge 2$ and Clifford hierarchy orders $h$ that the intersection point $(a_*(h), b_*(h)) = \bigl(1 - \frac{2(\beta+1-h)}{\beta(\beta-1)},\; \frac{\beta+1-h}{\beta}\bigr)$ lies identically on both bounds, simplifies at $h = 2$ to $(\frac{\beta-2}{\beta}, \frac{\beta-1}{\beta})$, and shifts strictly by $(-1/\beta, +2/(\beta(\beta-1)))$ per level of the Clifford hierarchy.
   - `ahlfors_beta_css_scaling_saturation`: universal proof for all $L$ and $\beta \ge 2$ that $n = L^\beta, k = L^{\beta-2}, d = L^{\beta-1}$ saturate both $k^{\beta-1} d^2 = n^{\beta-1}$ and $d^\beta = n^{\beta-1}$.
   - `uniform_metric_doubling_iteration`: universal proof of the doubling-to-Assouad covering iteration `eq:uniform-intrinsic-cover` ($Q^m = Q\cdot (2^{m-1})^s$ for $Q = 2^s$).
2. **Exact $\mathbb{F}_2$ CSS & Check-Graph Audits (`verify_intrinsic_geometry_quantum_codes_capacity_sharp.py`):**
   - Independently built the 2D toric CSS codes ($L = 2, 3, 4, 5$: $[\![2L^2, 2, L]\!]$) and 3D cubic toric CSS codes ($L = 2, 3$: $[\![3L^3, 3, L]\!]$), verifying exact commutation $H_X H_Z^T = 0$ over $\mathbb{F}_2$, exact $\mathbb{F}_2$ Gaussian ranks (`k=2` in 2D, `k=3` in 3D), exact BPT saturation $kd^2 = n$, and uniform Ahlfors-2 BFS ball growth on the check connectivity graphs, plus all rational capacity-landscape coordinates for $\beta \in \{2, 5/2, 3, 7/2, 4, 5, 6\}$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_intrinsic_geometry_quantum_codes_capacity_sharp.py`](src/verify_intrinsic_geometry_quantum_codes_capacity_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: ce1524e4847087c0`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/IntrinsicGeometryQuantumCodesSharp.lean`](lean/IntrinsicGeometryQuantumCodesSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
