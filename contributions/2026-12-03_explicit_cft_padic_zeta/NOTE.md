# Explicit Class Field Theory for Totally Real Fields via $p$-adic $\zeta$-Functions (`arXiv:2612.00415`)

- **Paper:** Martí Roset (ETH Zürich) and Peter Xu (UCLA), *Explicit class field theory for totally real fields via $p$-adic $\zeta$-functions*, `arXiv:2612.00415` (`math.NT`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_explicit_cft_padic_zeta.py` (`OVERALL: ALL PASS`, `11 ms`, SHA-256 `664a79a101832c1b28d67e69cbda521722126fa86376d3522a539dd7c7389062`)
  - Deterministic certificate: `certificates/explicit_cft_padic_zeta_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/ExplicitCftPadicZeta.lean` (`20/20` theorems, `1.51 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`12` completely axiom-free `[]`**)

## Key Verified Results

1. **Three-Admissible-Character Decomposition & Concrete Totally Real Field Realizations (`Lem. 2.6`, `Lem. 2.7`, `Prop. 2.8`, `Thm. 2.9`, `T1–T7`, `T11`, Check 1):**
   - Axiom-free (`[]`) group-theoretic proofs of the exact character factorization $\psi \nu \eta = (\chi\theta)(\eta\theta)\eta = \chi$ (`T1`), total oddness & admissibility parity at $p$ (`T2`), Galois-kernel compositum inclusion $H_\chi \subseteq H_\psi H_\nu H_\eta$ (`T3`), and $(p-1)$-th power $\mathbb{Q}_p^\times$-torsion elimination (`T11`).
   - Explicit pure-integer CRT witnesses for `Lemma 2.6` and `Lemma 2.7` on BOTH:
     - **Real quadratic $F = \mathbb{Q}(\sqrt{5})$ ($d = 2$):** sign-spanning $(-1, \varphi)$ (`T6`, `[]`), totally negative $a = -11 + 3\varphi$ at $q = 11$ (`tr = -19 < 0, norm = 79 > 0`, Legendre `(+1, -1)`, `T4`, `[]`), and totally positive $a = 10 + 2\varphi$ at $p = 19$ (`tr = 22 > 0, norm = 116 > 0`, Legendre `(+1, -1)`, `T5`, `[]`), plus $p = 29, 31$.
     - **Cyclic totally real cubic $F = \mathbb{Q}(\zeta_7 + \zeta_7^{-1})$ ($d = 3, x^3 + x^2 - 2x - 1 = 0$):** pure-integer Sturm sign brackets isolating all 3 real roots + sign-spanning $(-1, x, x+1)$ (`T7`, `[]`), and explicit Lagrange-CRT totally positive/negative witnesses at completely split $p = 13$ with Legendre signature `(+1, -1, -1)`.

2. **Single-Prime Generator Descent (`Lem. 2.12`, `Prop. 2.13`, `Cor. 2.14`, `T8–T10`, Check 2):**
   - Formalized both invariance cases of `Lemma 2.12` for $\beta = \sqrt{a}(w - w^{-1})$ (`T8`), the exact linear generator equivalence $\beta^2 = a(s - 2)$ where $s = w^2 + w^{-2}$ and quadratic polynomial $(w^2)^2 - s w^2 + 1 = 0$ (`T9`), and complex-conjugation anti-invariance $c(\beta) = -\beta \ne \beta$ forcing $\beta \notin H_{\chi_i}^+$ (`T10`).

3. **Inert-Prime $\mathbb{Q}_p$-Rationality & Norm-Degree Formula (`Sec. 3`: `Lem. 3.1`, `Thm. 3.2`, `Cor. 3.3`, `Thm. 3.4`, `T13–T16`, Check 4):**
   - Axiom-free (`[]`) general-group formalizations of `Lemma 3.1` conjugation identity (`T13`), `Theorem 3.2` valuation equivariance $\operatorname{ord}_{\mathfrak{P}}(\sigma' \tau \sigma(u)) = \operatorname{ord}_{\mathfrak{P}}(\sigma'(\tau\sigma\tau^{-1})u)$ (`T14`), and `Corollary 3.3` local rationality $\tau(\sigma u) = \sigma u$ for $\mathrm{Gal}(F/\mathbb{Q})$-fixed $\sigma$ (`T15`), verified exhaustively on dihedral groups $D_4, D_6, D_8, D_{10}$, plus `Theorem 3.4` norm-degree logarithm law $\log_p(x^d) = d \log_p(x)$ (`T16`).

4. **Stickelberger $T$-Smoothing Integrality & Brumer–Stark-Free Virtual Units (`Assumption 1.1`, `Appendix A`: `Prop. A.2`, `T12`, `T17–T20`, Check 3):**
   - Verified exact rational $L(\chi_D, 0)$ across 10 fundamental negative discriminants and exact $T$-smoothing integrality for all $\ell \in \{3, 5, 7, 11, 13, 17, 19\}$ (`T19` proving $2 \mid (1 \pm \ell)$ and $3 \mid (1 - \chi_{-3}(\ell)\ell)$).
   - Formalized the minus-part Stickelberger identity $c \Theta_{R, T} = -\Theta_{R, T}$ (`T17`, `[]`), `Proposition A.2` virtual-unit valuation $\operatorname{ord}_{\mathfrak{P}}(\sigma(\alpha^{\Theta})) = h \cdot \zeta_{R, T}(\sigma, 0)$ (`T18`), and $(p-1)h$ exponent matching bypassing Brumer–Stark (`T20`).
