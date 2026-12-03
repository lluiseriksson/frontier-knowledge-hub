# More on Even Graph Cohomology Cancellations (`arXiv:2611.40176`)

- **Paper:** Andrija Tomorad & Marko Živković, *More on even graph cohomology cancellations* (`arXiv:2611.40176`, University of Zagreb, `math.QA`/`math.CO`, Nov 2026) — proves that all cancellations in even Kontsevich graph cohomology $\mathcal{H}(\mathrm{GC}_0, \delta)$ occur exclusively on **even pages** of a spectral sequence on $(\mathrm{H}_{\ge 0}\mathrm{GC}_{-1,0}[1], \delta_\Sigma + \Delta)$ filtered by edge-hair excess $f = e + h - v$.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact signed graph-complex verifier (`OVERALL: ALL PASS`, `3,287 ms`, SHA-256 `9c34252986450797b5e73d23ecd1c13e72c4dadfc8af1c019ca31efed94b3713`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `6` axiom-free `[]`).

---

## Key Verified Constructions, NEW Contracting Homotopy & 7 Manuscript Errata

### 1. Full Exact Signed Graph-Complex Verification of `Appendix B`, `Lemma 6`, and `Cor. 6` (`T1`–`T11`, `T17`, `T20`)
We implemented the full co-invariant signed graph complex $(\mathrm{V}_v\mathrm{E}_e\mathrm{H}_h\mathrm{GC} = (\bar{\mathrm{V}}_v\bar{\mathrm{E}}_e\bar{\mathrm{H}}_h\mathrm{GC} \otimes \mathrm{sgn}_e)_{\mathbb{S}_v\times\mathbb{S}_h\times\mathbb{S}_e})$ in exact rational arithmetic:
- **Exact `Appendix B` page-2 cancellation ($L_5 \leftrightarrow 10 T$):** Verified $\delta(L_5) = 0$, $\delta(T) = 0$, $(\delta+\Delta)^2 = 0$ on $G_2, G_3$, $\delta(G_2) = +G_1$, $\Delta(G_2) = -4M$, $\delta(G_3) = -M$, $\Delta(G_3) = +T$, so $(\delta+\Delta)(G_2 - 4G_3) = G_1 - 4T$ identically, and $\frac{1}{3!}[\Sigma_3, L_5] = \frac{15}{6} G_1 = \frac{5}{2} G_1 \sim 10 T$ (`T17`, `T20`).
- **Loop survival parity (`T8`):** Confirmed $L_n \ne 0 \iff n \equiv 1 \pmod 4$ directly in the signed co-invariant engine ($n = 3..8$) and universally via cycle-rotation & reflection edge-permutation parity.
- **Maurer–Cartan & Exponential Lemmas (`T6`, `T7`, `T9`–`T11`):** Verified $-\delta\Sigma + \frac{1}{2}[\Sigma, \Sigma] = 0$ on all corolla-splitting trees $T_{p,q}$ ($m=1..15$), `Lemma 1`, `Lemma 2`, `Lemma 6` ($e^{\pm\chi}\circ\nabla = \pm\Delta\circ e^{\pm\chi}$, noting $\nabla = \sum_{x\ne y}\nabla_{xy}$ over ordered pairs matches $\Delta\circ\chi = \nabla$), and `Cor. 6` conjugation $(-1)^{e-v}$.

### 2. NEW Explicit Universal Contracting Homotopy for `Proposition 5` (`prop:2`, Decorated Edge-String Complex $E_{s_0,s_1}$) (`T12`–`T16`)
In `Prop. 5` (`lines 745–752`), the paper deduces acyclicity of every multi-run decorated edge complex $E_{s_0, s_1}$ qualitatively via a tensor-product argument. We construct an **explicit 1-line contracting homotopy $h$** on ALL multi-run words: if the first maximal constant run has even length $r_1$, delete one letter from it; if $r_1$ is odd, return $0$:
- Verified exact $d^2 = 0$ on all `252` words of length `2..7`, exact $\mathbb{Q}$-Betti numbers of all four endpoint complexes $E_{(+,+)}, E_{(+,-)}, E_{(-,+)}, E_{(-,-)}$ (`dim 1` for matching endpoints, `0` for mismatched), AND verified $dh + hd = \mathrm{id}$ on all `1,004` multi-run words of length `2..9`.
- **Universally proved $dh + hd = \mathrm{id}$ for ALL $r_1 \ge 1$ in Lean 4.36.0 (`T12`)**, alongside `T13`–`T16`.

### 3. Complete Audit of `Theorem 7` & `Appendix A Table 1` — 7 Manuscript Errata Catalogued (`T18`–`T19`)
All 16 TikZ arrows in `Table 1` (`lines 870–885`) have $\Delta d = +1$ and **even** page shift $\Delta b \in \{2, 4, 6, 8, 10, 12, 14\}$ (`T18`), matching `Thm. 7`'s even-shift grading (`T1`–`T4`). Our line-by-line audit catalogued **7 concrete errata**:
1. **`Table 1` (`line 852`, col `d=17`, row `b=0`):** Prints `0` instead of `1` for the loop class $L_{17}$ ($4\cdot 4+1=17$), contradicting both `line 340` AND the paper's own TikZ arrow `(mag-3-15) -> (mag-11-16)` (`line 874`, page `8`) starting at `(b=0, d=17)` (`T19`).
2. **`Eq. (17)` (`line 414`):** Missing factor $\frac{1}{2}$ in $\delta_\Sigma = \sigma - [\Sigma', \cdot]$ (should be $\frac{1}{2}\sigma - [\Sigma', \cdot]$, matching `lines 300, 572`).
3. **Proof of `Thm. 7` (`line 834`):** Writes *"no non-zero maps on its **even** pages"* instead of **odd** pages (opposite of `Thm. 7` statement `line 822` and `Appendix B` page-2 cancellation `line 935`).
4. **`Eq. (25)–(26)` (`lines 764, 769`):** Writes tensor product $\mathbb{K} \otimes (\mathrm{fGCc}[-1], \delta)$ instead of direct sum $\mathbb{K} \oplus (\mathrm{fGCc}[-1], \delta)$.
5. **`Line 495`:** Conflates indices $i$ in $\chi_x^i(\Gamma)\circ\Sigma_i$ (should be $\chi_x^k(\Gamma)\circ\Sigma_j = -(-1)^{|\Gamma|}k\phi_x^j(\chi_x^{k-1}(\Gamma))$) and omits subscript $x$ on $\chi_x^{k-1}$.
6. **`Lemma 2` proof (`lines 541, 543`):** Spurious `\pm` before `s_x` (should be `+`) and missing subscript $x$ on `\phi_x^{2k+1}` and `\alpha_x(\Gamma)`.
7. **`Appendix A & B` (`lines 840, 888, 893, 956`):** Appendix A title/label/prose says *"odd"* instead of *"even"* graph cohomology, and `line 956` writes `[\chi(L_3)]` instead of `[[L_5, \Sigma_3]]` ($L_3 = 0$ in $\mathrm{GC}_0$).

---

## Artifacts
- Verifier: [`src/verify_even_graph_cohomology_cancellations.py`](src/verify_even_graph_cohomology_cancellations.py)
- Certificate: [`certificates/even_graph_cohomology_cancellations_cert.json`](certificates/even_graph_cohomology_cancellations_cert.json)
- Lean 4.36.0 proof: [`lean/EvenGraphCohomologyCancellations.lean`](lean/EvenGraphCohomologyCancellations.lean)
