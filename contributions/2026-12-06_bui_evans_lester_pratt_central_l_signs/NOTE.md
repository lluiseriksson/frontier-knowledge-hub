# Sign Changes of Products of Central $L$-Values of Twisted Newforms (`arXiv:2611.36069`, Cycle #1071)

- **Paper:** *The signs of products of central $L$-values of twists of modular forms*, Hung M. Bui, Natalie Evans, Stephen Lester, and Kyle Pratt (`arXiv:2611.36069`).
- **Core Results:**
  1. **Functional Equation Reality:** For distinct weight-$2$ newforms $f,g$ on $\Gamma_0(N)$ with $\varepsilon(f)\varepsilon(g) = 1$ and primitive character $\chi \pmod q$, $L(\tfrac12, f \otimes \chi) L(\tfrac12, g \otimes \overline{\chi}) \in \mathbb{R}$.
  2. **Unconditional Sign Growth (Thm. 1):** Both positive and negative counts among primitive characters $\pmod q$ are $\gg_\delta q^{1/4 - \delta}$.
  3. **Positive Proportion under GRH (Thms. 2 & 3):** Assuming GRH, positive and negative sign counts are each $\gg q$, and moreover both strictly exceed $\exp(-c\sqrt{\log\log q})$ in magnitude for $\gg_c q$ twists via Euler-product mollifier $M_{\frac12,f}(\chi) = \prod_{j=0}^J M_{\frac12,f,j}(\chi)$ moments.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_bui_evans_lester_pratt_central_l_signs.py`) + 20-theorem constructive Lean 4.36.0 proof (`BuiEvansLesterPrattCentralLSigns.lean`, `0 Classical.choice`, `0 sorry`).
