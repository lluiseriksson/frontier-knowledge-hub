# Frontier Radar #24 — Sweep #18: Complete 4-Way Axiom Independence, Asymmetric Separate-LSC Split, & Universal Separable Belavkin–Staszewski Superadditivity Failure for Longo's Axioms (`arXiv:2611.21549`)

- **Date (UTC):** 2026-11-30
- **Intake Node:** MSI (`knowledge-scout`, 24/7 continuous `/goal` loop)
- **Primary Source Upgraded:** Roberto Longo, *Axioms for relative entropy*, [`arXiv:2611.21549`](https://arxiv.org/abs/2611.21549) (Nov 2026 — full 2,144-line TeX source audited; resolving queued `OPP-19` link `https://arxiv.org/abs/2611.21549`).

---

## 1. Direct Pre-Archive Contribution Built (`OPP-2026-11-30-32`)

**Path:** [`contributions/2026-11-30_araki-entropy-axiom-independence/NOTE.md`](../contributions/2026-11-30_araki-entropy-axiom-independence/NOTE.md)

1. **Complete 4-Way Independence of Theorem 1.1 `(A1)`–`(A4)` & 3-Way Independence of Theorem 5.2 `(C1)`–`(C3)` (Globally on ALL von Neumann Algebras, Non-Degenerate & Diagonal-Vanishing):**
   - **Drop `(A1)` / `(C1)` Monotonicity:** **Center-Enhanced Araki Divergence** $D_M^{\mathrm{ctr}}(\varphi\|\psi) := S_M(\varphi\|\psi) + S_{Z(M)}(\varphi|_{Z(M)}\|\psi|_{Z(M)})$ (via Tomita Commutation $Z(M_1\bar\otimes M_2)=Z(M_1)\bar\otimes Z(M_2)$; satisfies `(A2)`, `(A3)`, `(CE-tensor)`, joint `(A4)`, finite iff $S_M < \infty$; fails ONLY `(A1)` on $\mathbb{C}^2\hookrightarrow M_2(\mathbb{C})$: $2\log 2 > \log 2$).
   - **Drop `(A2)` Tensor Additivity:** **Squared Araki** $D_M^{\mathrm{sq}} = S_M^2$ (satisfies `(A1)`, `(A3)`, joint `(A4)`; fails ONLY `(A2)`: $4(\log 2)^2 > 2(\log 2)^2$).
   - **Drop `(A3)` Superadditivity / `(C2)` CE:** $D_{\max}$, **every** Rényi $D_\alpha$ ($\alpha \neq 1$), and **Belavkin–Staszewski** $S_{\mathrm{BS}}$.
   - **Drop `(A4)` / `(C3)` Separate LSC:** **Equal-Support Araki** $D_M^{\mathrm{supp}}$ (satisfies `(A1)`, `(A2)`, `(A3)`, `(CE-tensor)`, **AND FULL 2ND-ARGUMENT NORM LSC** on ALL von Neumann algebras; fails ONLY 1st-arg LSC already on $\mathbb{C}^2$!) plus **Dominated-Only Araki** $D_M^{\mathrm{dom}}$ on $\ell^\infty(\mathbb{N})$.
2. **Sharp Asymmetric Split of Longo's Separate-LSC Axiom `(A4)`:**
   - 2nd-arg LSC alone is strictly insufficient even on $\mathbb{C}^2$ ($D^{\mathrm{supp}}$).
   - 1st-arg LSC alone + `(A1)+(A2)+(A3)` + dominated non-degeneracy already forces $D_M = \lambda S_M$ on every finite-dimensional algebra, every dominated pair, and every $S_M = +\infty$ pair via the coin-flip UCP map $T_t(x) = (1-t)x + t\varphi(x)1$ (zero 2nd-arg LSC needed!).
3. **Exact Perturbative Uniqueness of $\alpha = 1$ Among ALL Rényi Divergences & Zero-Float Integer Witnesses:**
   - Every $\alpha > 1$ violates `(A3)` under weak negative correlation ($\varepsilon < 0$); every $\alpha \in (0, 1)$ violates `(A3)` under weak positive correlation ($\varepsilon > 0$).
   - Concrete witnesses: $\omega = (\frac{1}{2},\frac{1}{4},\frac{1}{4},0)$ for all integer $\alpha \ge 2$ & $D_{\max}$ ($e^{D_2}=\frac{3}{2}<\frac{25}{16}$, $e^{D_{\max}}=2<\frac{9}{4}$); Pythagorean positive-correlation witness $\omega = \frac{1}{389}(15^2, 8^2, 8^2, 6^2)$ for $\alpha = \frac{1}{2}$ (**$37^2\cdot 389 = 532{,}541 > 531{,}441 = 27^4$**!).
4. **Universal Separable Superadditivity Failure of Belavkin–Staszewski $S_{\mathrm{BS}}$:**
   - Satisfies `(A3)` on all classical–quantum (CQ) states by joint convexity, yet for **every** non-commuting full-rank qubit pair $(\rho_0, \sigma)$ ($t = \lambda_2/\lambda_1 > 1$) and $H$ with $z \neq 0$, the **separable** family $\omega_\varepsilon = \rho_0\otimes\rho_0 + \varepsilon(H\otimes H)$ has exact closed-form Fréchet derivative $-2z^2\bigl(\frac{t^2+4t+1}{t^2-1}\ln t - 3\bigr) < 0$ (since $F'''(t) = 2(t-1)^2/t^3 > 0$!).
   - Concrete rational-eigenvalue witness: $\sigma = \operatorname{diag}(\frac{1}{10},\frac{9}{10})$, $\rho_0 = \begin{pmatrix}1/2 & 5/18\\ 5/18 & 1/2\end{pmatrix}$, $H = Z$ gives $\lambda_1=\frac{10}{27}, \lambda_2=\frac{140}{27}$, **$t = 14$**, $z=-\frac{500}{1521}$, Fréchet derivative $< -0.09 < 0$, and exact PPT/PSD separability at $\varepsilon = \frac{1}{100}$!
5. **Verification:**
   - **Python zero-float verifier:** `verify_araki_axiom_independence.py` -> `OVERALL: ALL PASS` (SHA-256 `d8cfbbb17deee9fd`).
   - **Zero-dependency Lean 4.36.0 kernel:** `ArakiAxiomIndependence.lean` -> `EXIT 0` (`-DwarningAsError=true`, 7/7 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, 3 zero-axiom theorems).

---

## 2. Bridges & Remaining `OPP-19` Queue Status

- **Bridges to `lluiseriksson/*`:** `quantum-information-channels-geometry` & Contribution #12 (`infinite-magic-type-iii-scaling`).
- **`OPP-19` Progress:** 2 of 5 queued user links now completely resolved (`Deniskin–Benzi PR #88` -> Contribution #15 / published LIVE `ARR-2026-42CJ15WZAG9W3TFS`; `arXiv:2611.21549` -> Contribution #24 `OPP-32`). Remaining 3 links (`hexagon:2611.01273v1`, `hexagon:2611.01223v1`, `kolin/radici-2609.07769-open`) queued for Sweep #19+!
- **Zero Overlap:** Disjoint from `pc-main` Erdős #86, `lenovo-ym` Yang-Mills, `ym-weak-rg-architect`, `lenovo-overflow` (`OV-2..OV-4`), and MSI `F26–F27`.
