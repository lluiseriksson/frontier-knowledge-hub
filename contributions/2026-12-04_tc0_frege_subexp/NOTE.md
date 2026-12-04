# Audit & Verification Note — arXiv:2612.06123

**Title:** Uniform Subexponential $\mathsf{TC}^0$-Frege Refutations of CNFs  
**Authors:** Yuya Uezato (CyberAgent, Inc.; NII) & Sho Sonoda (RIKEN; CyberAgent, Inc.)  
**arXiv ID:** `arXiv:2612.06123` (`cs.CC` / `cs.LO`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #316 (Sweep `#4690`, Contrib `#4588`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — targeted deep-dive audit across the core mathematical architecture (`main.tex`, `sec01-intro.tex`, `sec01-proof-map.tex`, `sec06-kernel.tex`, `sec08-global.tex`, `sec09-blockproduct.tex`, `sec10-lift.tex`, `sec11-network.tex`, `sec12-transfer.tex`, `sec13-formal.tex`) confirms the deterministic subexponential-time bounded-depth $\mathsf{PTK}$ ($\mathsf{TC}^0$-Frege) refutation algorithm achieving depth $\Dabs = 4546$ and size/time $2^{O(m/\log\log(m+4))}\operatorname{poly}(|F|)$ (and $2^{f_k(n)}\operatorname{poly}(|F|)$ with $f_k(n) = o(n)$ for bounded width $k$).

Key mechanisms audited & verified:
1. **Cube Determinant Pencil & Degree Budget (`Section 6`, `Theorem 6.1`):**
   - Window polynomials $\phi_j(k)$ interpolate $(-1)^k$ on central Hamming-weight windows $I_j = \{a_j,\dots,a_j+j\}$ ($a_j = \lfloor(D-j)/2\rfloor$).
   - Window layers $L_\ell$ satisfy $L_\ell \chi_c = 0$ whenever $|c| \in I_{j-1}$ ($\ell \ge j$), trapping all rows of the masked layer $L_\ell^{x,y}$ inside a subspace $W_j = \Pi_0 V_j + \Pi_1 V_j$ of dimension $\le 2 \cdot \#\{c : |c| \notin I_{j-1}\}$.
   - Nested row-space multilinearity bounds $\deg_t \det \tilde M(t) \le \bud(D) \le 2 \cdot 2^D \sqrt{D}$ (for $D=1..6$: $\bud(D) = 2, 6, 14, 34, 76, 172 < D\cdot 2^D$), while $\det \tilde M(1) = \sgn(p \mapsto \bar p) \prod_p [x_p = y_{\bar p}]$.
   - Balanced row splitting along direction $s$ (`Proposition 6.5`) decomposes $\det M(t,z)$ as a polynomial sum over even balanced sets $C$ ($|C\cap R_0| = |C\cap R_1|$) and pins $c \in \{0,1\}^C$, keeping left/right factors block-local.
2. **Global Atlas Decomposition & Block-Product Identity Tests (`Sections 7–9`, `Theorem 9.2`):**
   - Balanced atlas construction maps degree-$\le \Delta$ bipartite incidence networks with $M$ wires into $N \le M + 4\Delta K^2$ cube cells over $[L]^d$, yielding an hereditary good direction for flat square-lifting tuples (`Lemma 10.2`: $R_s(\boldsymbol\mu) \le 2TN/\sqrt{d}$).
   - Nested fraction-free prefix bases ($M_j B_j = \Delta_j I$, $\Delta_j = \det C_j \neq 0$) eliminate all rational division, enabling polynomial-size integer transition tests across incompatible layouts (`Theorem 9.2`).
3. **Descent Lifting, Depth Accounting & Transfer Reductions (`Sections 10–13`):**
   - Non-recursive flat expressions $\Flat_i$ of operation depth $\le 4$ certify $\Rightarrow \ex P = 0$ at operation depth $\cstar = 16$, compiling under $d_0 = 250$ to $\Dsp = 18(d_0+2)+8 = 4544$.
   - Occurrence copies (`Lemma 12.2`, max 5 clauses/var, $+0$ depth), Impagliazzo–Paturi–Zane weak-sunflower sparsification (`Lemma 12.5`, $+0$ depth, $g_k(n) = o(n)$), and clause splitting (`Lemma 12.3`, width $\le 3$, $+2$ depth) yield $\Dabs = 4546$.
   - Formalization scope (`Section 13`): `shosonoda/lean-cs` commit `40e8c4b` (`518` files, `295.6k` lines) machine-checks `Theorems 1.1, 1.2, 12.1` and `21` Comparator declarations under standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`; applications in `sec-applications.tex` are paper-only.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_tc0_frege_subexp.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Builds full window operators $A_j$, layers $L_j$, and character matrices on $\{0,1\}^D$ ($D = 1..4$), checking $A_j \chi_c = \phi_j(|c|)\chi_c$, $A_D = \tau_{[D]}$, layer annihilation $L_\ell \chi_c = 0$ on $I_{j-1}$, and exact $\bud(D) \in \{2, 6, 14, 34, 76, 172\}$ with $\bud(D)^2 \le 4\cdot 4^D \cdot D$ for $D=1..6$.
   - Computes exact polynomial matrix determinants $\det \tilde M(t) \in \mathbb{Z}[t]$ over $\{0,1\}^D$ ($D=1..3$) for nontrivial label pairs $(x,y)$, confirming $\det \tilde M(1) = \sgn(\bar p)\prod_p [x_p = y_{\bar p}]$, $\deg_t \det \tilde M(t) \le \bud(D)$, and exact row-splitting identity (`Proposition 6.5`) over all balanced subsets $C$ and pins $c$ for $D=2, 3$.
   - Constructs fraction-free prefix bases over mismatched layouts (4-pair wire equality $Q$ over `{(a,u),(b,v)}` vs `{a,b},{u,v}`), verifying exact nonzero determinant $\Delta_j$, adjugate $M_j B_j = \Delta_j I$, transition identities, and two-layout agreement (`Theorem 9.2`).
   - Verifies $\Dsp = 4544$, $\Dabs = 4546$, and $\spe(m) = m/\log_2\log_2(m+4)$ monotonicity/sublinearity bounds.
   - Emits `certificates/tc0_frege_subexp_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/Tc0FregeSubexp.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
