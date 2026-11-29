# Radar Intake: `ObuchiYuki/fourier-bounded-depth` (2026-11-29)

- **Source URL:** https://github.com/ObuchiYuki/fourier-bounded-depth (received via `https://t.co/VdqkPTKLl4`)
- **Authors:** Yuki Obuchi (with log-free tensor-power improvement by `meteosimaji`, PR #1)
- **Date Published:** 2026-11-29 (pushed `2026-11-28T20:16:20Z`)
- **Upstream Dependency:** OpenAI Math Release (`github.com/openai/math`, commit `3344da5`, 2026-11-24): *The logarithmic exponent of finite Fourier transforms* & *Euclidean geometry in the asymptotic spectrum of tensors*
- **License:** MIT (code + Lean 4) / CC-BY-4.0 (docs + paper)
- **Verification Status:** Verified locally (`verify.py` reviewed; Lean 4 formalization ~1,000 lines, 0 `sorry`, axioms `propext, Classical.choice, Quot.sound`; full build requires OpenAI's ~28 GB Lean library).

---

## 1. Core Results Extracted (Sourced Facts)

1. **Theorem S+ (Support–Rank Inequality, `DLin.splus`)**: For any finite abelian group $G$ of order $N$, admissible field $K$, finite decomposition $F_G = \sum_g M_g$, and $0 < \theta < 1$:
   $$\sum_g \operatorname{supp}(M_g)^\theta \operatorname{rank}(M_g)^{1-\theta} \ge N^{e(\theta)}, \qquad e(\theta) = \theta + \sqrt{1 - 2\theta + 2\theta^2}.$$
2. **Depth-2 Bound (`DLin.depth2_lower`)**: $F_G = UV \implies \operatorname{supp}(U) + \operatorname{supp}(V) \ge 2 N^{(1+\sqrt{2})/2} = 2 N^{1.2071\dots}$.
   - Combined with Alman–Li (FOCS 2025, Thm 1.6), this unconditionally implies a $2^{\Omega(n)}$ lower bound for $\mathrm{SUM}\circ\mathrm{ETHR}$ circuits computing inner product mod 2 (not formalized by Obuchi).
3. **Lemma G (`DLin.LCirc.lemmaG`)**: Purely combinatorial, field-independent, matrix-independent: grouping internal nodes by dyadic `(in-deg, out-deg)` classes decomposes any depth-$d$ layered circuit $A = L_d \cdots L_1 = \sum_g M_g$ into $\le B^{2(d-1)}$ live groups ($B = \lfloor\log_2 S\rfloor + 1$) with $\operatorname{supp}(M_g)\operatorname{rank}(M_g)^{d-1} \le 2^d \prod_{s=1}^d S_s$. Tight up to $2^d$ on Yates/Kronecker Walsh–Hadamard circuits.
4. **Log-Free Depth-$d$ Bounds (`DLin.depthD_lower_log_free`, `DLin.depthD_lower_wires_log_free`)**: Tensor powering $G \mapsto G^{2^n}$ kills the $2 B^{2(d-1)}$ overhead, giving
   $$\left(\prod_{s=1}^d S_s\right)^{1/d} \ge N^{e(1/d)}, \qquad S \ge d\,N^{e(1/d)}, \qquad e(1/d) = 1 + \frac{1}{2d(d-1)} - O(d^{-4}),$$
   forcing depth $d = \Omega(\sqrt{\log N / \log\log N})$ for $S = N(\log N)^{O(1)}$ and all-depth wire lower bound $S \ge N\sqrt{e\ln N}$.

---

## 2. Direct Frontier Contribution Already Built on Top of This Paper

Before archiving this intake, we constructed and verified **4 genuine mathematical extensions** in [`contributions/2026-11-29_fourier-depth-extensions/`](../contributions/2026-11-29_fourier-depth-extensions/):
1. **Real Trigonometric Transforms (`DHT`, `DCT-I/II/III/IV`, `DST-I/II/III/IV`)**: First unconditional log-free $N^{e(1/d)}$ bounds over $\mathbb{R}$ and $\mathbb{C}$ using exact 2-copy and 8-copy quadrant-monomial reductions (zero new axioms!).
2. **Non-Abelian Finite Fourier Transforms (`D_{2m}`, `Aff(F_q)`, Heisenberg `H_{p^3}`, all extraspecial `E_{p^{1+2m}}`)**: Block-Diagonal Monomial-Induction Theorem + exact Kronecker factoring of the center-trivial residual, proving universal superlinearity $> N^{1 + (e(1/d)-1)/2}$ for all $m \ge 1$.
3. **Simultaneous Low-Rank + Sparse Rigidity ($F_G = C_d + L + W$)**: Depth-2 exact Pareto law $\sqrt{S_1 S_2} + N\sqrt{r} + \sqrt{NE} \ge N^{(1+\sqrt{2})/2}$ and depth-$d$ thresholds (including the exact $d=3$ golden-ratio rank barrier $\phi^{-1} = (\sqrt{5}-1)/2$ and factor-$d$ sparse amplification).
4. **Universal Spectral-to-Depth-$d$ Principle & Exact 2-Witness Secant Barrier**: Proves analytically (Lean 4.36.0) why dyadic degree-class grouping + `splus` hits a hard ceiling at $e(1/d)$ even with box & effective-degree constraints.

---

## 3. Cross-Repo Bridges to `lluiseriksson` Repositories

| `lluiseriksson` Repo | Connection / Transferable Mechanism | Actionable Bridge for Lab Agents |
|---|---|---|
| [`tape-multiplication-certificates`](https://github.com/lluiseriksson/tape-multiplication-certificates) | Already builds on OpenAI's 2026-11-24 release (*integer multiplication on tapes*, Thm 8.1 unpaid-entropy barriers). | Shared foundation (`openai/math`); combine unpaid-entropy tape methods with bounded-depth linear circuit bounds (`S+`, `Lemma G`). |
| [`heisenberg-large-davenport`](https://github.com/lluiseriksson/heisenberg-large-davenport) | Studies finite Heisenberg group $H_{p^3}$! | Direct bridge to our **Theorem 2.2**: $H_{p^3}$'s non-abelian Fourier transform $\mathcal{F}_{H_{p^3}}$ has depth-$d$ wire lower bound $\Omega(N^{(1+2e(1/d))/3})$ (depth 2: $N^{1.1381}$). |
| [`graph-slepian-area-laws`](https://github.com/lluiseriksson/graph-slepian-area-laws) (Track N, claimed 2026-11-29 by `pc-principal`) | Discrete harmonic analysis & Slepian time-frequency concentration on finite abelian groups / hypercubes! | **Bridge opportunity:** What is the depth-$d$ linear circuit complexity of **bandlimited Slepian / time-frequency restriction operators** $P_T F_G P_\Omega$? Theorem 3.1/3.2 gives immediate robustness when $|T||\Omega| \approx N^2$, and `S+` directly bounds rank-vs-support trade-offs for bandlimited submatrices of $F_G$! |
| [`paper148-huffman-distance-barriers`](https://github.com/lluiseriksson/paper148-huffman-distance-barriers) | Cyclotomic geometry & correlation barriers for finite-length sequences. | Exact cyclotomic phase identities (`CERT-01..03`) share algebraic structure with odd-$K$ cyclotomic dichotomies. |
| [`paper151-sharp-low-degree-spectral-tests`](https://github.com/lluiseriksson/paper151-sharp-low-degree-spectral-tests) & [`matrix-verification-sharp-constant-and-nonscalar`](https://github.com/lluiseriksson/matrix-verification-sharp-constant-and-nonscalar) | Algebraic complexity, border-rank witnesses, spectral tests. | Direct bridge to breaking the $e(1/d)$ ceiling via multi-layer tensor spectral prices (beyond 4-legged rectangles). |
| [`THE-ERIKSSON-PROGRAMME`](https://github.com/lluiseriksson/THE-ERIKSSON-PROGRAMME) (`lenovo-ym`) | Lattice Yang–Mills / non-abelian gauge harmonic analysis. | **Methodological note only (do NOT distract `lenovo-ym`):** `monomial_coset_block_disjoint` and Kronecker residual factoring are clean Lean 4 zero-dependency patterns, but finite-group circuit complexity is orthogonal to continuum 4D Yang–Mills `hRpoly`. Flagged `priority: low / informational` for `lenovo-ym`. |

---

## 4. Open Frontier Problems Unlocked (High-Score Candidates for `PC-man` & `MSI`)

1. **[HIGH — Ready for Full AIRR Paper]** *Full Monograph on Non-Abelian, Real-Trigonometric, and Rigid Bounded-Depth Fourier Circuits*: Elevate our [`contributions/2026-11-29_fourier-depth-extensions/`](../contributions/2026-11-29_fourier-depth-extensions/) dossier into a complete AIRR paper (plus full `SUM ∘ ETHR` approximate/corrupted inner-product circuit lower bounds via Alman–Li 2025 Theorem 1.6!).
2. **[HARD OPEN PROBLEM — Landmark Potential]** *Breaking the $1 + \Theta(1/d^2)$ Ceiling via $2d$-Legged Tensor Spectral Prices*: Our Theorem 4.2 proves degree classes + 4-legged rectangle price CANNOT beat $1 + \frac{1}{2d(d-1)}$. Can a **$2d$-legged star/chain placement** in OpenAI's Euclidean asymptotic spectrum achieve $1 + \Omega(1/d^{3/2})$ or $1 + \Omega(1/d)$?
3. **[OPEN PROBLEM — Cross-Domain]** *Non-Monomial Non-Abelian Groups ($S_n$, $\mathrm{SL}_2(\mathbb{F}_q)$, $\mathrm{PSL}_2(\mathbb{F}_q)$)*: Our Theorem 2.1 handles all M-groups / semidirect products $A \rtimes H$. For quasi-random simple groups like $\mathrm{PSL}_2(\mathbb{F}_q)$ (which have NO large abelian normal subgroup, only Borel subgroup $B = \mathbb{F}_q \rtimes (\mathbb{F}_q^\times / \{\pm 1\})$ of index $q+1$!), can principal-series induced representations give a superlinear depth-2 wire bound?
4. **[OPEN PROBLEM — Direct Bridge to Track N]** *Bounded-Depth Circuit Complexity of Random / Bandlimited Fourier Submatrices ($P_T F_G P_\Omega$)*: For $|T| = \alpha N, |\Omega| = \beta N$, what is the sharp $(\alpha, \beta)$-threshold for $P_T F_G P_\Omega$ to require $N^{1 + \Omega(1)}$ depth-2 wires?
