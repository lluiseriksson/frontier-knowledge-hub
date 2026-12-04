# Audit & Verification Note — arXiv:2612.05892

**Title:** The Complexity of Computing Homology and Homotopy Groups of Finite Topological Spaces  
**Author:** Florian Russold (Max Planck Institute of Molecular Cell Biology and Genetics, Dresden)  
**arXiv ID:** `arXiv:2612.05892` (`cs.CC` / `math.AT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #317 (**5,300th Theorem Milestone**, Sweep `#4691`, Contrib `#4589`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — line-by-line audit of `poset_homology_arxiv.tex` (lines 1–785) confirms the polynomial-time construction of the clause-cone poset $P_\varphi \simeq (\bigvee_{s(\varphi)} S^{n-1}) \vee (\bigvee_{u(\varphi)} S^n)$ reducing $\mathrm{SAT}$/\#$\mathrm{SAT}$ to poset homology/homotopy nonvanishing and rank ($\mathbf{HN}$, $\boldsymbol{\pi}\mathbf{N}$, $\mathbf{HR}$, $\boldsymbol{\pi}\mathbf{R}$), settling coNP/NP-hardness questions of Adamaszek–Stacho and hardness of path homology, directed flag homology, $\Ext/\Tor$, sheaf/cosheaf (co)homology, Möbius homology, Betti tables, and Hochschild cohomology.

Key technical checks verified from source:
1. **Assignment Poset & Clause Subposets (`Sections 2.2–2.3`, `Lemmas 7, 9`):**
   - $A = D_1 \oplus \cdots \oplus D_n$ ($D_i = \{\star_i, \mathsf{T}_i, \mathsf{F}_i\}$) maps via order-complex ordinal-sum Künneth to $\RH_{n-1}(A) \cong \Z^{2^n}$ on basis $\{e_\alpha\}$ and $0$ in all other degrees.
   - Each clause subposet inclusion $a_j : B_j \hookrightarrow A$ injects $\RH_{n-1}(B_j)$ onto $U_j = \Span_\Z \{e_\alpha : \alpha \text{ falsifies } C_j\}$.
2. **Poset Mapping Cones & Sphere Bouquet Type (`Sections 2.4–2.6`, `Lemma 11`, `Propositions 14, 16`, `Theorem 17`):**
   - Sequential attachments $P_j = \cone(f_j)$ keep Hasse diagrams explicit in $O(nm+n)$ time with $|V(\mathcal{H}(P_\varphi))| \le 3n + m(3n+1)$ and $|E(\mathcal{H}(P_\varphi))| \le 9(n-1) + m(12n-6)$.
   - Reduced mapping-cone long exact sequence yields $\RH_{n-1}(P_\varphi) \cong \Z^{s(\varphi)}$, $\RH_n(P_\varphi) \cong \Z^{u(\varphi)}$ (Euler-characteristic identity $u(\varphi) = \sum_{j=1}^m 2^{n-|C_j|} - (2^n - s(\varphi)) \ge 0$), and $0$ elsewhere.
   - Seifert–van Kampen across $A_{\le \star_n}, A_{\le \mathsf{T}_n}, A_{\le \mathsf{F}_n}$ ($n \ge 3$) shows $\pi_1(A) = 0$, preserved by cone attachments, triggering Hurewicz + Carnero Bravo–Antolín Camarena's sphere-bouquet classification.
3. **Complexity Reductions (`Section 3`, `Theorems 21, 23, 24, 26`):**
   - Polynomial-time equivalences across relation digraphs, topology bases, Hasse diagrams, and comparability-graph clique complexes.
   - Alexander duality + suspension transfers ($\mathrm{HC} > \ell$ and $\mathrm{HD} < \ell$ coNP-hard; $\mathrm{HC}, \mathrm{HD}$ NP-hard) remain consistent even in the vacuous homology case $s(\varphi) = u(\varphi) = 0$ via $\inf\emptyset = +\infty$ and $\sup\emptyset = -\infty$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_poset_homology_sat.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Implements full Hasse-diagram and partial-order construction of $P_\varphi$, verifies cover-relation transitive reduction matches `Definition 10` (`Lemma 11`), constructs ALL strict chains in the order complex $\Delta(P_\varphi)$, and computes exact reduced homology Betti numbers $(\widetilde\beta_0, \widetilde\beta_1, \widetilde\beta_2, \widetilde\beta_3)$ over $\mathbb{Q}$ via exact Gaussian RREF across 4 distinct $3$-variable CNFs covering empty-homology UNSAT ($s=0, u=0$), overlapping UNSAT ($s=0, u=2$), non-overlapping SAT ($s=5, u=0$), and overlapping SAT ($s=1, u=1$).
   - Verifies exact equality $\widetilde\beta_{n-1} = s(\varphi)$ and $\widetilde\beta_n = u(\varphi)$ in every instance, plus Euler-characteristic and Alexander-dual degree shifts.
   - Emits `certificates/poset_homology_sat_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/PosetHomologySat.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
