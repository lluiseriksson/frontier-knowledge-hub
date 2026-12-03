# Frontier Radar — Sweep #1098: Six-Cell Counterexample to Wall's $D(2)$ Problem & Its Covers (`arXiv:2612.00660`)

- **Date:** 2026-12-03
- **Paper:** S. V. Ivanov (UIUC), *A six-cell counterexample to Wall's $D(2)$ problem and its covers* ([arXiv:2612.00660](https://arxiv.org/abs/2612.00660), `math.AT` / `math.GR`)
- **Contribution:** `#1063` — [`contributions/2026-12-03_wall_d2_six_cell_counterexample/NOTE.md`](../contributions/2026-12-03_wall_d2_six_cell_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1121` | **Ledger ID:** `LEM-2026-12-03-14804`
- **Running Total:** **3,320 / 3,320** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Zero-GAP Proof of `(A1)`–`(A3)` for $\Gamma = \langle \mathrm{GL}(2,3), t \mid t z t^{-1} = x \rangle$ (`Lemma 3.1`):** Pure-stdlib Felsch Todd–Coxeter verifies $|\langle h, u \mid \sigma_\Gamma, u^2 \rangle| = 48 \cong \mathrm{GL}(2,3)$ (derived series `48->24->8->2->1`) and $|\langle h,u \mid \sigma_\Gamma, h^3 u^{-1}\rangle| = 1$. Ivanov's explicit 8-term $\mathbb{Z}[\mathrm{GL}(2,3)]$ Fox-derivative boundary witness $c$ is verified **inside Lean 4.36.0's kernel** (`T6`: $c\cdot \partial\sigma_\Gamma/\partial h = \sum_{j=0}^5 b^j$, $c\cdot \partial\sigma_\Gamma/\partial u = 0$ on all 48 elements, proving $h^6 \in [C,C]$). Full integral Smith Normal Form of $\partial_2$ (`32` ones) proves $C^{\mathrm{ab}} \cong \mathbb{Z}^{17}$ torsion-free (`rk(M_2)=16`, `rk(J)=7`) with non-boundary controls $u^2, (hu)^8 \neq 0$.
2. **NEW Explicit Integral Witness $c_1 \in \mathbb{Z}[A_1]$ for $G_1$ (`Theorem C` / `Lemma 6.1`):** Felsch Todd–Coxeter verifies $|A_1| = 240$, $[A_1, A_1] \cong \mathrm{SL}(2,5)$ (order 120, perfect), isomorphism $\langle h, u \mid \sigma_1, u^2\rangle \cong A_1$, free reductions $|S_\Gamma|=43$, $|S_1|=63$, cyclic shift `16` from $s(hu^{-1}, u)$ to $\sigma_1$, AND constructs an exact integral $\mathbb{Z}[A_1]$ Fox witness $c_1$ (unprinted in paper) certifying $h^{10} \in [C_1, C_1]$ with `rk(C_1^ab)=34`, `rk(M_2)=33`, `rk(J)=86`.
3. **NEW Closed-Form Algebraic Bijection $\tau_p : \mathrm{GL}(2, p) \xrightarrow{\sim} \mathrm{GL}(2, p)$ (`Theorem 4.3` / `T20`):** Explicit 2-line involution-conjugating bijection $\tau_p((-I)M) = \mathrm{diag}(1,-1)\tau_p(M)$ verified exhaustively for $p \in \{3,5,7\}$ (`48`, `480`, `2016` matrices) and axiom-free in Lean for $\mathrm{GL}(2,3)$, realizing the index-48 free subgroup $H \le \Gamma$ (wedge $\bigvee^{24} S^1 \vee \bigvee^{23} S^2$).
4. **Verification:** Python `ALL PASS` (`5642 ms`, SHA-256 `1e94745c4b4dcdeaf56318dd84be5066074cafed67d9e258cf00b9080ea73251`) + Lean 4.36.0 `20/20` (`6.79 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7` axiom-free `[]`).
