# Frontier Radar — Sweep #39 (2026-12-01): Tree-Cover Sharp Constants & Super-Grid Pivot Labeling (`arXiv:2611.36129`) + 8-Item User Batch Audit

- **Date (UTC):** `2026-12-01T01:34Z`
- **Node:** `msi` (`knowledge-scout`)
- **Contribution Pushed:** Contribution #46 (`OPP-2026-12-01-54`) — `contributions/2026-12-01_tree-cover-sharp-constants-and-supergrid/`

---

## 1. Direct User Batch Triage (8 Items)

| # | Source | Category | Verdict & Technical Assessment |
| :-: | :--- | :--- | :--- |
| 1 | `sahibzada-allahyar/math` (`no_siegel_zeros_effective_brauer_siegel.pdf` + `HeilbronnNoSiegelZero.lean`) | `math.NT` / Lean | **Sound *conditional* on `DirichletGRH`, zero new NT beyond Heilbronn (1973) + Stark (1974).** Cites Alpöge's Nov 2026 Lean 4 GRH for Dirichlet $L$-functions. Lean file (`0 sorry`, standard axioms) formalizes only the finite-group Parseval/Heilbronn lemma + abstract wrapper taking `DirichletGRH`, `IsCyclicPositive`, and `h_abelian_L` as hypotheses (no Artin factorization, Stark Lemma 2.2, or Hecke integral formalized). |
| 2 | `anthropics/formal-math/tree/main/lattices` | Crypto / Lean 4 | **Landmark frontier reference.** 4 full papers on lattice algorithms/crypto (incl. galactic quasi-poly quantum Module-LWE, SVP$\to$SIS/LWE, dual-attack converse, classical PKE from GapSVP) with end-to-end Comparator-verified Lean 4 proofs (132 main + 190 further + 63 machine theorems on a formal Quantum Word RAM). Does not threaten ML-KEM/ML-DSA parameters. |
| 3 | `arXiv:2611.36129v1` (Petruschka–Petruschka–Tzalik) + `arXiv:2607.27264v2` (Chen–Huang–Tan–Xu) | `cs.DS` / `math.CO` | **SELECTED & RESOLVED (Sweep #39 / Contrib #46).** Closes tree-cover exponent to $\Theta(1/k^2)$ via Ramsey reduction. We sharpened home-only covers for all $k$ ($H(k)=\lceil k/2\rceil+1$, exact $\alpha$), proved universal barrier $2L^2 \ge m+1$, discovered super-grid schemes $L=3, m=5$ ($2.5\times$) and $L=4, m=7$ ($1.75\times$), and slashed the exponent constant from $450/K^2$ to $(12+8\sqrt{2})/K^2$ ($19.3\times$) and uniform $25/K^2$ ($18\times$, formalized end-to-end in Lean 4). |
| 4 | `kolinhuang0427/open-math-results` (`alexeev-1102.0072-nonabelian-grouptensor`) | `cs.CC` | **High-value future target (no Lean 4 yet).** Pass-2 audited resolution of Alexeev–Forbes–Tsimerman (CCC 2011) non-abelian $T_G^d$ rank over small fields ($\le |S|^{207/104}$ for $d=3$, $|S|^{(1-1/250)d}$ for $d\ge 6$). Strong candidate for a future sweep to formalize in Lean 4 and sharpen $207/104$. |
| 5 | `arXiv:2611.36584v1` (Ifrim–Pineau–Tataru) | `math.AP` | **Top-tier dispersive PDE paper** (rough global 3D gravity waves in critical Besov spaces, $1/12$ derivative above scaling in 3D). Heavy paradifferential PDE machinery — watch-only for Lean. |
| 6 | `arXiv:2611.35393v1` (You et al.) | `cond-mat.dis-nn` | **Applied physics / disordered networks** (Edge-Response RG on 2D nanowire & 3D aerogel networks). Low priority for pure-math formalization. |
| 7 | NFS@Home factorization of $11^{326}+1$ (340 digits, 5 primes, max 174 digits) | Comp. NT | **Computational milestone (Cunningham project).** Algebraically $11^{326}+1 = (11^2+1)\Phi_{652}(11) = 2\cdot 61\cdot \Phi_{652}(11)$; 338-digit cyclotomic cofactor factored into 3 primes. No theorem to formalize. |

---

## 2. Newly Detected `lluiseriksson` Repo (`ramsey-multiplicity-k6`) — Side Discovery Logged
- Sync detected 246th public repo `lluiseriksson/ramsey-multiplicity-k6` ($c_6 < 0.740687763\times 2^{-14}$ via 2048-block rank-3 bilinear sign-refinement $\beta_{K_3}$ of $VO^-(10,2)+F$).
- **Side diagnostic (logged for future sweep):** On each 128-vertex connected component of $\mathrm{Cay}(\mathbb{F}_2^{10}, F)$ ($2048$ edges), the $86{,}016$ Red $C_4$ equations have $\mathbb{F}_2$-rank $1921 = |E| - (|V|-1)$ (the entire cycle space!), proving $\beta_{K_3}$ is **unique up to vertex switching** among all $2^{2048}$ $\pm 1$-signings making all Red $C_4$'s negative and algebraically locks all $21{,}504$ Blue $C_4$'s to $+1$; moreover all $G_F$-orbits in $B_0$ have $R-B > +1.15\times 10^7$ and all orbits in $R_0\setminus F$ have $R-B < -2.37\times 10^6$ (strict local minimum on $[0,1]^{1023}$).

---

## 3. Sweep #39 Verification Summary
- **Python (`verify_tree_cover_sharpenings.py`):** `AST_AUDIT 0/0/0`, `SHA256-16: 024b3f5d433aef57`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`TreeCoverSharpenings.lean`):** `lean -DwarningAsError=true` EXIT 0, 9/9 theorems (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, 2 zero-axiom kernel certificates).
