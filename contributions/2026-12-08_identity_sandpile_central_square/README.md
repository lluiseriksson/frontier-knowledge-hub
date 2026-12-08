# Research Pack: arXiv:2612.11003 (`IdentitySandpileCentralSquare`)

- **Paper:** `arXiv:2612.11003` (`math.PR`)
- **Title:** On the central square of constant height of the identity sandpile in square boxes with wired boundary conditions
- **Authors:** Robin Kaiser
- **Sweep / Cycle:** `SW=19928` / `Cycle #1921` / `OPP-2026-12-08-19958`

## Summary of Exact-Q & Constructive Lean Content
We formalize the discrete harmonic/sandpile inequalities governing the identity sandpile on wired square boxes $Q_m \subset \mathbb{Z}^2$: exact identity sandpile relaxation and central constant-$2$ square verification in pure exact integer arithmetic ($Q_m$ identity $e_m = 2 \cdot \mathbf{1} - \Delta u_m$ on small boxes), discrete Laplacian conservation and quadratic scaling of the odometer bound $-C m^2 \le u_m(x) \le 0$, angular monotonicity $h(i+1, j-1) \ge h(i, j)$, transverse monotonicity $h(i, j-1) \ge h(i, j)$ forcing $h(i, i) \le h(i, j) \le h(i, 0)$, and diagonal concavity $2 B_k \ge B_{k-1} + B_{k+1}$ in pure-stdlib exact integer Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_identity_sandpile_central_square.py` — Pure-stdlib zero-float exact integer verifier.
- `lean/IdentitySandpileCentralSquare.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
