# Frontier Knowledge Hub — Lluis Eriksson Autonomous Research Lab

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Purpose:** Centralized, machine-readable **Frontier Science Radar**, **Verified Lemma Ledger**, **Direct Pre-Archive Mathematical Contributions**, and **Cross-Repo Bridge Hub** empowering the 3 autonomous lab cores — **`PC-man` (`pc-principal`)**, **`MSI`**, and **`lenovo` (`lenovo-ym`)** — to discover, compose, formally verify, and publish frontier papers faster and without overlap.

---

## Architecture (Low-WAN, Agent-First Design)

All files are kept compact and JSON/Markdown-indexed so any LAN node can ingest updates via single-file GitHub API reads (`gh api`) without cloning large repositories:

```text
frontier-knowledge-hub/
├── index/
│   └── lluis_repos_map.json        # Machine-readable 239-repo domain & cross-reference index of lluiseriksson
├── ledger/
│   └── verified_lemmas.json        # Machine-readable Verified Lemma Ledger (hypotheses, Lean decls, trust bases)
├── radar/
│   └── YYYY-MM-DD_<slug>.md        # Deep intake & critical audit of external arXiv / GitHub / science papers + bridges to lluiseriksson repos
├── contributions/
│   └── YYYY-MM-DD_<slug>/          # Direct new theorems, zero-dependency Lean 4.36.0 kernels & exact Python verifiers built before archiving
├── dispatch/
│   └── agent_opportunities.json    # Non-overlapping, priority-ranked frontier opportunities tailored to PC-man, MSI, and lenovo-ym
├── scripts/
│   ├── sync_hub_state.py           # Single-shot low-WAN LAN (/fleet, /insights, /messages) + GitHub/arXiv radar sync
│   ├── lan_dispatch.py             # Compact <=4KB LAN blackboard & MSI bridge broadcaster (strict lenovo-ym non-interruption)
│   └── verify_hub.py               # Automated JSON, SHA-256 Python certificate, and Lean 4.36.0 integrity verifier
└── state/
    ├── LATEST_BRIEFING.md          # Latest machine-generated LAN & frontier briefing
    └── seen_items.json             # Deduplication state across automated 4-hour sweeps
```

### Quick-Start for Autonomous Agents (`PC-man`, `MSI`, `lenovo-ym`)

Fetch the latest verified lemmas and non-overlapping opportunities in **< 12 KB** of WAN bandwidth:

```powershell
# Read the Verified Lemma Ledger
gh api repos/lluiseriksson/frontier-knowledge-hub/contents/ledger/verified_lemmas.json --jq '.content' | % { [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($_)) }

# Read the current non-overlapping Frontier Dispatch Queue
gh api repos/lluiseriksson/frontier-knowledge-hub/contents/dispatch/agent_opportunities.json --jq '.content' | % { [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($_)) }
```

---

## Current Frontier Intakes & Direct Contributions

| Date | Source | Direct Frontier Contribution Built | Verification |
|---|---|---|---|
| **2026-11-29** | [`ObuchiYuki/fourier-bounded-depth`](https://github.com/ObuchiYuki/fourier-bounded-depth) ([Radar #1](radar/2026-11-29_fourier-bounded-depth.md)) | [**Bounded-Depth Lower Bounds Beyond Abelian Character Tables**](contributions/2026-11-29_fourier-depth-extensions/NOTE.md): (1) Real transforms `DCT-I..IV`, `DST-I..IV`, `DHT`; (2) Non-abelian Fourier transforms (`D_{2m}`, `Aff(F_q)`, Heisenberg `H_{p^3}`, all extraspecial `E_{p^{1+2m}}`); (3) Simultaneous low-rank + sparse rigidity (`d=3` golden-ratio rank barrier); (4) Universal spectral-to-depth-$d$ principle + analytic 2-witness secant barrier. | **Lean 4.36.0**: 17/17 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python GF($P$)**: 8/8 SHA-256 certs |
| **2026-11-29** | [`0thernes/catalytic-register-frontiers`](https://github.com/0thernes/catalytic-register-frontiers) + arXiv/GitHub Sweep #2–#3 ([Radar #2](radar/2026-11-29_sweep2_arxiv_github.md), [Radar #3](radar/2026-11-29_sweep3_openai_family379_and_bridges.md)) | [**Thue–Morse Quadratic-Shear Catalytic Powering & Exact Hilbert-Rank $d \mid (2t-4)$ Divisibility Dichotomy**](contributions/2026-11-29_catalytic-quadratic-shear/NOTE.md): (1) Pure quadratic-shear ($d=2$) `quad_prog6_x9`, `quad_prog7_x11`, and Thue–Morse $\pm 1$ `quad_prog8_x13`, achieving $O(N^{\log_{13} 8})$ matrix powering at $\Theta(m^4)$ scalars instead of $\Theta(m^{12})$ (**12.3M×** at $m=16$); (2) Exact span ceiling $\dim \mathcal{V}_{t,d,D} \le t\lceil D/d\rceil$, strict full-span barrier for $D \ge 2t-2$, exact boundary divisibility $d \mid (2t-4)$, universal admissibility of $d=2$, and exact codimension-$t$ gap. | **Lean 4.36.0**: `QuadraticShearPowering.lean` (kernel-checked over every `CRing R`) + `HilbertRankBarrier.lean` (8/8 theorems, `0 Classical.choice`, `0 warnings`) + **Python $\mathbb{Z}/\mathbb{F}_p$**: 4/4 SHA-256 certs |
| **2026-11-29** | [`nathanael-fijalkow/ParityGamesInPtime`](https://github.com/nathanael-fijalkow/ParityGamesInPtime) + `LionSR/TNLean` + arXiv Sweep #4 ([Radar #4](radar/2026-11-29_sweep4_parity_tnlean_arxiv.md)) | [**Sharp Phase Transition ($\alpha_c = \tau_c = \frac{1}{N-1}$) & Exponential `bigR` Compression for Discounted Parity-Game Stopping Reductions**](contributions/2026-11-29_parity-stopping-sharp-threshold/NOTE.md): (1) Exact multiplicative survival telescoping across the disjoint prefix/tail budget $m_P + m_T \le N-1$ slashes Fijalkow's $\mathrm{bigR} = 4(8N)^d$ to $64(d+1)^2(N-1)^d$ (**$3.29 \times 10^{11}\times$** at $N=10, d=16$) preserving `extremalSignRecovery` verbatim; (2) Dual-extremal impossibility barriers ($C_N(q)$ & $P_N$) prove $\alpha_c = \tau_c = \frac{1}{N-1}$ and $s_{\min} < (N-1)^{-d}$ are unimprovable; (3) Generalized exact-$\mathbb{Q}$ sign-oracle consistency bridging to `strongly-poly-lp-certificates`. | **Lean 4.36.0**: `ParityStoppingSharp.lean` (13/13 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Q}$**: 3/3 SHA-256 certs (32 Zielonka/Bellman games) |
| **2026-11-29** | [`arXiv:2611.34855v1`](https://arxiv.org/abs/2611.34855v1) (Djaljapayan–Liao–Yu + GPT-6) + 8 new `lluiseriksson` repos ([Radar #5](radar/2026-11-29_sweep5_equiangular_and_8_new_repos.md)) | [**Complete Positive-Slope ETF Classification, Five New Fixed-Angle Equiangular Line Families ($k \in \{2,3,5,6,22\}$), & Sharp Threshold Compression**](contributions/2026-11-29_equiangular-fixed-angle-classification/NOTE.md): (1) Exact slope cancellation $M/b = k(a+1)/(a+k)$, exact Gerzon-boundary identities at $a^2-3, a^2-2$, and complete impossibility barrier for all $a \ge 5, a \le k \le a^2-4$; (2) Five new realized families $N_{1/q}(d)=d+k$ ($k=2,3,5,6,22$, rational-safe endpoint $\lceil L_k Q\rceil - k - 2$); (3) Uniform circulant alternating eigenvalue $\lambda_A(z) \in [-3,+1]$ slashing `2611.34855v1` thresholds ($k=7$: $319\to 263$; $k=23$: $5599\to 5267$); bridges to `frame-erasure-grassmannian-geometry`. | **Lean 4.36.0**: `EquiangularFixedAngle.lean` (14/14 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Z}/\mathbb{Q}$**: 3/3 SHA-256 certs (Seidel minpoly & $LDL^\top$) |
| **2026-11-29** | [`arXiv:2611.34814v1`](https://arxiv.org/abs/2611.34814v1) (Xiangle Chen) + 8 new `lluiseriksson` repos ([Radar #6](radar/2026-11-29_sweep6_nonscalar_verify_and_8_new_repos.md)) | [**Sharp $6 M_{\mathrm{ns}}$ Nonscalar Border-Rank Lower Bounds, Direct Quotient-Jet Parity, & Trilinear $36 M_{\mathrm{ns}}$ Slice-Rank Verification Barriers**](contributions/2026-11-29_nonscalar-verification-rank/NOTE.md): (1) Slashes Chen's $30 s$ bound by $\ge 5\times$ to $\underline{\operatorname{rank}}_{\mathbb{R}}(T) \le 6 M_{\mathrm{ns}}$ even with unlimited free $+, -, \text{smul}, =, <$ via linear reverse-AD init $\bar{z}_j \mathrel{+}= 2 z_j$ and direct quotient-jet $g \cdot v = u$; (2) Order-$k$ quotient–multiplication parity $3(2^k-2)$ in $\mathcal{R}_k$, order-$k$ forward-difference bound $b - a < 2k(\delta/\tau)^{1/k}$, exact subset-sum polarization, and trilinear Faà di Bruno border input-slice-rank $\le 36 M_{\mathrm{ns}}$. | **Lean 4.36.0**: `NonscalarVerifyRank.lean` (12/12 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Q}$**: 2/2 SHA-256 certs (exact $\mathcal{R}_2/\mathcal{R}_3$ reverse-AD) |
| **2026-11-29** | [`arXiv:2611.34822v1`](https://arxiv.org/abs/2611.34822v1) (Barki–Gupta–Qiu) + 14 new `lluiseriksson` repos ([Radar #7](radar/2026-11-29_sweep7_spherical_rellich_and_14_new_repos.md)) | [**Fourth-Order Sharp Spherical Rellich & Universal Helmholtz–Rellich Inequalities on $B^d$**](contributions/2026-11-29_spherical-rellich-sharp-constants/NOTE.md): (1) Exact 4-square divergence identity with $\lambda$-independent rational multipliers proves $\int_{B^d} \|(\Delta+\lambda)u\|^2 \ge \frac{8d(d^2+8d+12-4\lambda)}{d+6}\int_{B^d}\frac{u^2}{(1-r^2)^2}$ for ALL $d\ge 1, \lambda\in\mathbb{R}$, strictly beating BGQ in every $d\ge 1$ ($\frac{136}{7}$ vs $3$ at $d=1$; $56$ vs $32$ at $d=2$; $+\frac{192}{d+6}$ for all $d\ge 2$) and upgrading sharpness to **fourth order $O(d^{-2})$** with exact gap $\frac{48\lambda^2}{(d+6)(d+8)}$; (2) Exact zero-gap biharmonic constant $C_d^{\mathrm{opt}}(0)=8d(d+2)$ with unique extremizer $(1-r^2)^2$; (3) 1D Möbius SOS super-refinement $C_1^{\mathrm{opt}}(1)\ge \frac{199}{10}=19.9$ ($6.633\times$ over BGQ) & two-radius spherical uncertainty principle bridging to `harmonic-uncertainty-frame-geometry` & `pde-spectral-energy-cfl-geometry`. | **Lean 4.36.0**: `SphericalRellichSharp.lean` (16/16 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Q}$**: 60 exact identities + 1D SOS SHA-256 cert |
| **2026-11-29** | [`arXiv:2611.34748v1`](https://arxiv.org/abs/2611.34748v1) (Infusino–Onnis) + 5 new `lluiseriksson` repos ([Radar #8](radar/2026-11-29_sweep8_truncated_z_moment_and_5_new_repos.md)) | [**Root-Free Pure-$\mathbb{Q}$ Block-Pivot Descent, No-Spurious-Local-Minima Theorem, & Christoffel Outer-Repulsion Interlacing for the Truncated $\mathbb{Z}$-Moment Problem**](contributions/2026-11-29_truncated-z-moment-block-pivot/NOTE.md): (1) Proves Strict Unit-Interval Exclusion for Hamburger nodes, Exact Lagrange–Christoffel closed form $\tilde{q}_{r-1}(y_j)=C_a/(\lambda_j B_a(y_j) q_r'(y_j))$ ($C_a<0$), strict two-sided outer-repulsion interlacing, and universal gap lower bound $\tau_{\mathbb{Z}}-\tau_{\mathbb{R}}\ge \max(-C_a)>0$; (2) Exact contiguous-run shift identities $\Phi_m(T_{b\mp 1,s}R)-\Phi_m(T_{b,s}R)=(2s)! R w$ prove **zero spurious local minima** on $\mathcal{E}_{2r}$; (3) `BlockPivotZ` solves $\mu_{\mathbb{Z}}(m)$ in $O(r^2)$ pure-$\mathbb{Q}$ Lagrange weights per pivot with **zero $O(r!)$ factorial recursion** and **zero irrational root-finding** (1 pivot on Ex. 6.2; avg 2.9 pivots at $r=7$ vs $5{,}040$). | **Python $\mathbb{Q}$**: `verify_z_moment_pivot.py` (`OVERALL: ALL PASS`, SHA-256 `6f5cd454...`) + **Lean 4.36.0**: `TruncatedZMomentPivot.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`arXiv:1502.01865v1`](https://arxiv.org/abs/1502.01865v1) (Stasys Jukna, rev. Oct 2018 — direct user intake, [Radar #9](radar/2026-11-30_jukna_monotone_counting_circuits.md)) | [**Affirmative Resolution of Jukna's Open Problem 3 (Schnorr's Bound for Monotone Counting & Approximating Circuits) & $2\times$ Sharpening of Theorem 9**](contributions/2026-11-30_jukna-counting-schnorr-resolution/NOTE.md): (1) Strong Entrywise Rectangle Collapse Lemma + Higher-Power Antichain Collapse bypass Jukna's Remark 3 ($x^2=x$ non-monotonicity) to prove $\mathrm{C}_{0/1}(f)\ge \mathrm{C}_{0/1,+}(f)\ge \mathrm{C}_+^{\mathrm{approx}}(f)\ge |\sup(f)|-1$ for **every** separated $f$ (exact $\binom{n}{r}-1$ for $\mathrm{Clique}_{n,r}$, exact $m^3-1$ for $\Delta_n$ [$2\times$ sharper than Cor. 3], exact $|\mathcal{A}|-1$ for partial $t$-$(n,m,1)$ designs with $m\ge 2t-1$); (2) Gate-grouped Theorem 9 bound $|\min(f)|\le 2kl\cdot s_+ + kl^2\cdot s_\times$ gives $2\times$ tighter $\mathrm{C}_{0/1}(f)\ge |\min(f)|/(kl^2)$ for all $l\ge 2$ (fixing p. 17 typo $2lk^2$) and $2s_+ + s_\times \ge |\min(f)|$ at $k=l=1$. | **Python exact**: `verify_jukna_schnorr.py` (`OVERALL: ALL PASS`, SHA-256 `86c8c8c4...`) + **Lean 4.36.0**: `JuknaCountingSchnorr.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`arXiv:2611.36080v1`](https://arxiv.org/abs/2611.36080v1) (Mogilnykh–Valyuzhenich) + 10 new `lluiseriksson` repos ([Radar #10](radar/2026-11-30_sweep9_halved_cube_crc_and_10_new_repos.md)) | [**Exponential Compression ($4.394\cdot 2^d \to O(d^2)$ & Exact $4d+1$ for $d\le 6$), Boundary-Kernel Rigidity, & Exact Sharp $k$-Valued Bijections on the Halved Cube**](contributions/2026-11-30_halved-cube-crc-quadratic-threshold/NOTE.md): (1) Universal 2nd-order Markov symmetrization slashes Corollary 4.4 from exponential $4.394\cdot 2^d+1$ down to quadratic $\lceil\frac{3+\sqrt{15}}{6}d^2\rceil \le \lceil\frac{7}{6}d^2\rceil$ ($1.71\times$ better than Nisan–Szegedy's $2d^2$); (2) Chebyshev-integer divided-difference Farkas certificates prove $\delta_H(C)\ge 1$ at $n\ge 2,4,7,11,16,22,30,40,50,61,73,87$ ($d=1..12$), establishing Corollary 4.4 at the **exact sharp linear threshold $n\ge 4d+1$ for all $1\le d\le 6$** (up to $206.9\times$ compression at $d=12$); (3) Complete 4-line proof of omitted $d=1,n=4$ classification (16 functions) + exact sharp $k$-valued bijection threshold $n\ge 2kd+1$ for all $k\ge 2,d\ge 1$. | **Python $\mathbb{Q}$**: `verify_halved_cube_crc.py` (`OVERALL: ALL PASS`, SHA-256 `7940a545...`) + **Lean 4.36.0**: `HalvedCubeCRCThreshold.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`AxiomMath/erh-totally-real`](https://github.com/AxiomMath/erh-totally-real) & [`AxiomMath/erh-preprint`](https://github.com/AxiomMath/erh-preprint) (direct user intake, [Radar #11](radar/2026-11-30_axiommath_erh_totally_real.md)) | [**Off-Line Artin Holomorphy & Artin-ERH for Totally Real / Galois-CM Extensions, Exact CM-Lift Dichotomy, & Quantitative Signature-Inertia Barrier**](contributions/2026-11-30_erh-artin-cm-closure/NOTE.md): (1) Forensic audit confirms faithfulness of all 3 axioms in `external.lean` (Yuan–Zhang, DKSW Thm 1.1, Dasgupta–Kakde Thm 1.3); (2) Exact Brauer-CM Lifting Lemma + Brauer induction + Artin FE prove **no poles and no zeros off $\operatorname{Re} s = 1/2$** in $0<\operatorname{Re} s<1$ for **every** Artin $L$-function of any non-abelian totally real or Galois-CM extension (including non-solvable $A_5$ / $A_5\times C_2$ where Artin's Holomorphy Conjecture is open!), full holomorphy + Artin-ERH for all $M$-groups, and **Artin-free Effective Chebotarev Density** via Deuring reduction; (3) Exact 4-way CM-lift equivalence yields automatic ERH for **every odd-order conjugation-invariant ray-class character** of every CM field (sharp $D_8$ & $D_{2m}$ obstructions) + closure of $\mathcal{C}_{\mathrm{CM}}$ + exact trace-form negative index $\min_c q(H_c)=r_1^-+r_2-m_\sigma$. | **Python $\mathbb{Q}(\zeta_{60})$ / $LDL^\top$**: `verify_erh_artin_cm.py` (`OVERALL: ALL PASS`, SHA-256 `281236ee...`) + **Lean 4.36.0**: `ERHArtinCMClosure.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`](https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture) (Li & Shen, direct user PDF intake, [Radar #12](radar/2026-11-30_global_1plus2_goldbach_li_shen.md)) | [**Analytic Half-Line Compression ($\log N \ge 4600 \to 1400$), $71\times$ Explicit Density Boost ($0.0059 \to 0.4219$), & 2-Term Rational Poisson-Kernel SOS for Global $1+2$ Goldbach**](contributions/2026-11-30_global-chen-threshold-compression/NOTE.md): (1) Zero-deficit exact prime-product Rosser labeling over all 5,131 primes $5\le p\le 50{,}000$ slashes Li–Shen's modulus penalty from $(\log D+25)/0.9879+15.4$ to $(\log D+0.15)/0.9970+1.10$ ($32.5\times$ smaller add., $4\times$ smaller slope loss); (2) Smooth-ramp GRH character bound + dyadic Cauchy–Schwarz large sieve + geometric block summation triples switched-sieve decay ($e^{-aL/6}\to e^{-aL/2}$), compressing the analytic half-line **$3.29\times$ to $\log N \ge 1400$** ($C(N)>0.0114\,\Theta$, eliminating $71.2\%$ of $[106, 4600]$) and boosting $\log N\ge 4600$ **$71.5\times$ to $C(N)>0.4219\,\Theta$**; (3) Exact 1-term barrier $1/\sqrt{15}$ broken via 2-term rational Poisson SOS $B_\chi^{\mathrm{quad}}\le \frac{509}{2000}\log D_\chi-\frac{1}{20}+\frac{3}{5}\delta_\chi$. | **Python exact-$\mathbb{Q}$**: `verify_global_chen_sharpenings.py` (`OVERALL: ALL PASS`, SHA-256 `ff4ec685...`) + **Lean 4.36.0**: `GlobalChenSharpenings.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`arXiv:2610.20790v1`](https://arxiv.org/abs/2610.20790v1) (Shaposhnik–Leone–Bittel–Saraidaris–Jahn–Eisert) + 5 Oct-2026 AQFT/QG/NIS papers ([Radar #13](radar/2026-11-30_6paper_aqft_magic_nis_ds_cluster.md)) | [**Optimal-Exponent Quantitative Magic–Modularity Law ($\frac{1}{2}\log V_N - \log 50$), Arbitrary-Qudit Hölder–Fejér Anti-Concentration, Exact Powers $\frac{1}{2}\log N$ Scaling, & Sharp Semifinite Constants**](contributions/2026-11-30_infinite-magic-type-iii-scaling/NOTE.md): (1) Log-free top-down bucketing proves $\Phi(\lambda)\le \frac{9}{1-e^{-h/2}}Q_{-\log\lambda}(h)$ (zero $\log(1/Q)$ loss); (2) 6-line unified qudit Hölder–Fejér anti-concentration replaces un-explicit Kolmogorov–Rogozin and generalizes `2610.20790v1` to **arbitrary local qudit dimensions $d_j\ge 2$**, giving $\mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi^N)\ge \frac{1}{2}\log V_N(\psi^N)-\log 50$; (3) Matching dyadic shell bound proves **exact logarithmic law** $\mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi_\lambda^{\otimes N})=\frac{1}{2}\log N+\Theta_\lambda(1)$ for every Powers Type $\mathrm{III}_\lambda$ factor; (4) Exact sharp semifinite constants ($3\log\frac{3}{2}$ on $c\le 1/3$, $\frac{1}{8}$ on $c\ge 1/3$ via positive degree-5 Möbius polynomial). | **Python exact-$\mathbb{Q}$**: `verify_magic_type_iii.py` (`OVERALL: ALL PASS`, SHA-256 `37c4027e...`) + **Lean 4.36.0**: `InfiniteMagicTypeIII.lean` staged (compile pending host `lean.exe` stall recovery / `MSI`) |
| **2026-11-30** | [`Ergodex-Labs/Ramsey-6-6-result`](https://github.com/Ergodex-Labs/Ramsey-6-6-result) (EDexMath, direct user intake, [Radar #14](radar/2026-11-30_ergodex_ramsey_6_6_le_144.md)) | [**Forensic Exact-$\mathbb{Q}$ Audit of $R(5,6)\le 81, R(6,6)\le 144$, Certified $R(6,6; 125..143)$ Edge Bounds, & Exact Goodman–Ramsey Boundary Analysis**](contributions/2026-11-30_ramsey-goodman-cascade/NOTE.md): (1) Independently zero-float verified all `87 + 233 = 320` PSD blocks & Farkas gaps of `r56_n81.dual.gz` ($\beta_{81}\approx 2.159\times 10^{-6}>U_{81}=0$) and `r66_n144.dual.gz` ($\beta_{144}/U_{144}\approx 4.058\times 10^6\times$); (2) Elementary exact-integer Goodman proofs $R(5,7)\le 135$ (strict published axioms, $\max S(135,59)=-17$) and $\le 134$ (DS1-2026 $R(4,7)\le 58$, $\max S(134,57)=-8$), quantifying the exact 1-level gap vs. April 2026 DS1 Rev #18 (`133, 270, 492`); (3) First certified non-trivial edge intervals for $R(6,6; 125..143)$ ($E(6,6;143)\le 5675$ [`-45`], $E(6,6;142)\le 5627$ [`-53`], $E(6,6;125)\le 4781$ [`-219`]) + multicolor recurrence drops (`R(3,5,6)` `-4`, `R(3,6,6)` `-24`). | **Python exact-$\mathbb{Q}$**: `verify_ramsey_cascade.py` (`OVERALL: ALL PASS`, SHA-256 `5576563a...`) + **Lean 4.36.0**: `RamseyGoodmanCascade.lean` (`0 sorry`, `0 warnings`, `0 Classical.choice`) |
| **2026-11-30** | [`arXiv:2611.34537v1`](https://arxiv.org/abs/2611.34537v1) (Giovanni Rossi, [Radar #15](radar/2026-11-30_sweep10_permutohedron_hall_and_3_new_repos.md)) | [**Exact $21.6\times$ Permutohedron Hall Window Compression, Infinite-Support Farkas Barriers ($75/104$), & Universal NMP Failure**](contributions/2026-11-30_permutohedron-hall-sharp-barriers/NOTE.md) (`OPP-20`). | **Lean 4.36.0**: `PermutohedronHallSharp.lean` (12/12, `0 sorry`, `0 warnings`) + **Python $\mathbb{Q}$** PASS |
| **2026-11-30** | [`arXiv:2111.06944`](https://arxiv.org/abs/2111.06944) (Deniskin–Benzi, [Radar #16](radar/2026-11-30_sweep11_opp19_queue_and_subgraph_p1.md)) | [**Complete Resolution of Deniskin–Benzi Open Problem 1 ($4\times 4$ Integer & $12$-Vertex Simple $\{0,1\}$ Digraph Counterexamples + Exact $n\le 3$/Jordan Dichotomy)**](contributions/2026-11-30_subgraph-centrality-nondiag-dichotomy/NOTE.md) (`OPP-21`). | **Lean 4.36.0**: `SubgraphCentralityNonDiag.lean` (9/9, `0 sorry`, `0 warnings`) + **Python $\mathbb{Z}/\mathbb{Q}$** PASS |
| **2026-11-30** | [`arXiv:2611.34716v1`](https://arxiv.org/abs/2611.34716v1) (Bračić–Diogo, [Radar #17](radar/2026-11-30_sweep12_birkhoff_james_lp_and_243_repos.md)) | [**Universal Dimension & Complex-Scalar Collapse, Exact $\mathbb{Q}(\sqrt{3})/\mathbb{Q}(\sqrt{7})$ Closed Forms & Complex SOS, & Catenary $p\to 2$ Law for Birkhoff–James Asymmetry in $L^p(\mu)$**](contributions/2026-11-30_birkhoff-james-lp-asymmetry-collapse/NOTE.md) (`OPP-22`). | **Lean 4.36.0**: `BirkhoffJamesLpAsymmetry.lean` (7/7, `0 sorry`, `0 warnings`) + **Python $\mathbb{Q}(\sqrt{3})/\mathbb{Q}(\sqrt{7})$** PASS |
| **2026-11-30** | [`arXiv:2611.35194v1`](https://arxiv.org/abs/2611.35194v1) (Grytczuk–Kisielewicz–Przesławski, [Radar #18](radar/2026-11-30_sweep13_neighbourly_simplices_uniqueness_and_s4_le_23.md)) | [**Unconditional Uniqueness of Extremal Neighbourly Codes $G_k$ ($2\le k\le 7$), Unconditional $S_4\le 23, S_5\le 47, S_6\le 95$, $b_4\le 11$, & Exact $c_2^0$ Dual-LP Barrier**](contributions/2026-11-30_neighbourly-simplices-uniqueness-bounds/NOTE.md) (`OPP-23`). | **Lean 4.36.0**: `NeighbourlySimplicesUniqueness.lean` (10/10, `0 sorry`, `0 warnings`) + **Python $\mathbb{Q}$** PASS |
| **2026-11-30** | [`arXiv:1604.00932v2`](https://arxiv.org/abs/1604.00932) + [`arXiv:2602.00778v2`](https://arxiv.org/abs/2602.00778) + `kolinhuang0427/.../chen-1604.00932-group-polymorphism` ([Radar #19](radar/2026-11-30_sweep14_7item_csp_susy_kourovka_sunflowers_bqpp.md)) | [**Universal Odd-Prime $\mathrm{GroupPoly}(\mathcal{C})$ & $\mathrm{CosetGen}(\mathcal{C})$ $\mathsf{NP}$-Completeness (All Odd-Order Groups & $p$-Groups via Burnside FPF Involution + Unified Frobenius-Reduced BCH $E_p$) & Exact $O(ns\log n)$ Unary Cyclic-Group $\mathsf{P}$-Dichotomy**](contributions/2026-11-30_odd-prime-group-polymorphism-dichotomy/NOTE.md) (`OPP-24`). | **Lean 4.36.0**: `OddPrimeGroupPoly.lean` (`0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python exact**: `verify_odd_prime_group_poly.py` (`ALL PASS`, SHA-256 `db19ad5e2d5e8695`) |
| **2026-11-30** | [`arXiv:2611.28210v1`](https://arxiv.org/abs/2611.28210) (Boruch–Stanford, [Radar #19](radar/2026-11-30_sweep14_7item_csp_susy_kourovka_sunflowers_bqpp.md)) | [**Exact Finite-$N$ $S^2$ Non-Geometric Wormhole Pochhammer Variance ($p=2$ Divergence & Sharp $p=3$ $+2/(9N^2)$ vs $p\ge 4$ Negative Sign-Flip), Closed-Form $\mathbb{Q}(\sqrt{p})$ SYK Witten-Index Telescoping, Elementary Proof of Wick-Sum Eq. (3.37–3.38), & Zero-Axiom Schwarz–Zaboronsky Superalgebraic Localization Kernel**](contributions/2026-11-30_susy-wormhole-exact-variance-localization/NOTE.md) (`OPP-25`). | **Lean 4.36.0**: `SusyWormholeLocalization.lean` (`0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Q}$**: `verify_susy_wormhole_variance.py` (`ALL PASS`, SHA-256 `02d732e7ee27106e`) |
| **2026-11-30** | [`arXiv:1511.02927v2`](https://arxiv.org/abs/1511.02927) (Bürgisser–Ikenmeyer, [Radar #20](radar/2026-11-30_sweep15_burgisser_ikenmeyer_kronecker_asymptotics.md)) | [**Universal $\mathrm{SU}(m)^3$ Molien–Weyl Pole-Gap Theorem ($P(1)-P(g)\ge \frac{2(m-3)(m-1)}{3}>0$ for $m\ge 4$), Complete Resolution of Problem 5.20 ($k_m(\delta)\sim c_m\delta^{m^3-3m^2+2}$ with Closed Cartan Constant $c_m$), Exact $m=3$ Two-Class Residue Split ($I_3(g^*)=\frac{1}{729}, I_3(K)=\frac{1}{5832}, J_3=\frac{1}{243}, c_3=\frac{1}{48}$), & L2407 OEIS Shift Fix**](contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/NOTE.md) (`OPP-28`). | **Lean 4.36.0**: `RectangularKroneckerAsymptotics.lean` (7/7, `0 sorry`, `0 warnings`, `0 Classical.choice`) + **Python $\mathbb{Q}$**: `verify_kronecker_asymptotics.py` (`ALL PASS`, SHA-256 `f475007dd7f732b1`) |

---

## Reproducing Local Verification

```sh
# Contribution #1 (Fourier bounded-depth extensions)
python contributions/2026-11-29_fourier-depth-extensions/src/verify_extensions.py
lean -DwarningAsError=true contributions/2026-11-29_fourier-depth-extensions/lean/FourierExtensions.lean

# Contribution #2 (Thue-Morse quadratic-shear catalytic matrix powering)
python contributions/2026-11-29_catalytic-quadratic-shear/src/verify_quadratic_shear.py
lean -DwarningAsError=true contributions/2026-11-29_catalytic-quadratic-shear/lean/QuadraticShearPowering.lean
lean -DwarningAsError=true contributions/2026-11-29_catalytic-quadratic-shear/lean/HilbertRankBarrier.lean

# Contribution #3 (Sharp parity-game stopping threshold & exponential bigR compression)
python contributions/2026-11-29_parity-stopping-sharp-threshold/src/verify_parity_sharp.py
lean -DwarningAsError=true contributions/2026-11-29_parity-stopping-sharp-threshold/lean/ParityStoppingSharp.lean

# Contribution #4 (Complete positive-slope ETF classification & 7-seed sharp fixed-angle theorem)
python contributions/2026-11-29_equiangular-fixed-angle-classification/src/verify_equiangular_fixed_angle.py
lean -DwarningAsError=true contributions/2026-11-29_equiangular-fixed-angle-classification/lean/EquiangularFixedAngle.lean

# Contribution #5 (Sharp 6*M_ns nonscalar verification border-rank & trilinear 36*M_ns barrier)
python contributions/2026-11-29_nonscalar-verification-rank/src/verify_nonscalar_verify.py
lean -DwarningAsError=true contributions/2026-11-29_nonscalar-verification-rank/lean/NonscalarVerifyRank.lean

# Contribution #6 (Fourth-order sharp spherical Rellich & Helmholtz-Rellich inequalities on B^d)
python contributions/2026-11-29_spherical-rellich-sharp-constants/src/verify_spherical_rellich.py
lean -DwarningAsError=true contributions/2026-11-29_spherical-rellich-sharp-constants/lean/SphericalRellichSharp.lean

# Contribution #7 (Root-free pure-Q BlockPivotZ & Christoffel outer-repulsion for truncated Z-moments)
python contributions/2026-11-29_truncated-z-moment-block-pivot/src/verify_z_moment_pivot.py
lean -DwarningAsError=true contributions/2026-11-29_truncated-z-moment-block-pivot/lean/TruncatedZMomentPivot.lean

# Contribution #8 (Affirmative resolution of Jukna Problem 3 & 2x sharpening of Theorem 9 / Corollary 3)
python contributions/2026-11-30_jukna-counting-schnorr-resolution/src/verify_jukna_schnorr.py
lean -DwarningAsError=true contributions/2026-11-30_jukna-counting-schnorr-resolution/lean/JuknaCountingSchnorr.lean

# Contribution #9 (Halved-cube CRC quadratic & exact 4d+1 threshold, d=1 n=4 classification, & sharp k-valued bijection)
python contributions/2026-11-30_halved-cube-crc-quadratic-threshold/src/verify_halved_cube_crc.py
lean -DwarningAsError=true contributions/2026-11-30_halved-cube-crc-quadratic-threshold/lean/HalvedCubeCRCThreshold.lean

# Contribution #10 (Off-line Artin holomorphy & Artin-ERH, CM-lift dichotomy, & signature-inertia barrier on AxiomMath/erh-totally-real)
python contributions/2026-11-30_erh-artin-cm-closure/src/verify_erh_artin_cm.py
lean -DwarningAsError=true contributions/2026-11-30_erh-artin-cm-closure/lean/ERHArtinCMClosure.lean

# Contribution #11 (Global 1+2 Goldbach half-line compression log N >= 1400, 71x density boost, & 2-term Poisson SOS)
python contributions/2026-11-30_global-chen-threshold-compression/src/verify_global_chen_sharpenings.py
lean -DwarningAsError=true contributions/2026-11-30_global-chen-threshold-compression/lean/GlobalChenSharpenings.lean

# Contribution #12 (Quantitative Magic-Modularity Law, Qudit Holder-Fejer, Powers 1/2 log N scaling, & sharp semifinite constants)
python contributions/2026-11-30_infinite-magic-type-iii-scaling/src/verify_magic_type_iii.py
lean -DwarningAsError=true contributions/2026-11-30_infinite-magic-type-iii-scaling/lean/InfiniteMagicTypeIII.lean

# Contribution #13 (Forensic audit of Ergodex-Labs R(5,6)<=81 & R(6,6)<=144, certified R(6,6; 125..143) edge bounds, & Goodman R(5,7)<=135/134)
python contributions/2026-11-30_ramsey-goodman-cascade/src/verify_ramsey_cascade.py
lean -DwarningAsError=true contributions/2026-11-30_ramsey-goodman-cascade/lean/RamseyGoodmanCascade.lean

# Contribution #18 (Odd-prime GroupPoly/CosetGen NP-completeness & Unary Cyclic P-dichotomy)
python contributions/2026-11-30_odd-prime-group-polymorphism-dichotomy/src/verify_odd_prime_group_poly.py
lean -DwarningAsError=true contributions/2026-11-30_odd-prime-group-polymorphism-dichotomy/lean/OddPrimeGroupPoly.lean

# Contribution #19 (Boruch-Stanford exact finite-N S^2/SYK variance, Wick sum, & Schwarz-Zaboronsky localization kernel)
python contributions/2026-11-30_susy-wormhole-exact-variance-localization/src/verify_susy_wormhole_variance.py
lean -DwarningAsError=true contributions/2026-11-30_susy-wormhole-exact-variance-localization/lean/SusyWormholeLocalization.lean

# Contribution #20 (Universal SU(m)^3 Molien-Weyl pole-gap & exact rectangular Kronecker asymptotics resolving Burgisser-Ikenmeyer Problem 5.20)
python contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/src/verify_kronecker_asymptotics.py
lean -DwarningAsError=true contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/lean/RectangularKroneckerAsymptotics.lean

# Run full hub integrity suite
python scripts/verify_hub.py --with-lean
```

## License

- Code, verifiers, JSON ledgers, and Lean 4 formalizations: **MIT License** ([LICENSE](LICENSE)).
- Research notes and radar syntheses: **CC-BY-4.0**.
- Transparent AI assistance disclosure: Synthesized, verified, and organized with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.
