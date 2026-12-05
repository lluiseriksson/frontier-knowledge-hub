# Weighted Error Terms & Exact Minimal Height of Totally $2$-Adic Algebraic Integers (`arXiv:2611.40795`)

- **Paper:** Lukas Pottmeyer (Universität Duisburg-Essen), *Weighted error terms in lower bounds for totally $p$-adic integers* (`arXiv:2611.40795`).
- **Core Number-Theoretic & Optimization Results Formalized:**
  1. **Weighted Multi-Polynomial Mahler/Height Lemma (`mainlemma`, `prop:up`):**
     For integer polynomials $\boldsymbol{f}=(f_1,\dots,f_k)$ and simplex weights $t_i \ge 0$ ($\sum t_i = 1$), any algebraic number whose Galois orbit avoids all roots of $f_i$ inside $S \subset \mathbb{Q}_p$ obeys $h(\alpha) \ge m_p(S,\boldsymbol{f},\boldsymbol{t})\log p - E(\boldsymbol{f},\boldsymbol{t})$, where local archimedean peaks $c_{f_i}(z)$ cancel anti-aligned peers. Taking $f_1(x) = x^{p-1}-1$, $f_2(x) = \frac{p-1}{2}x^{p-1} + \frac{p+1}{2}$ with optimal weights $(\frac{p^2-1}{p^2+3}, \frac{4}{p^2+3})$ pushes the error down to $\frac{1}{p-1}\log(2\frac{p}{\sqrt{p^2+3}})$, improving Dubickas–Mossinghoff's $\sqrt{p^2+1}$ bound to $u_p \ge \frac{1}{p-1}\log(\frac{1}{2}\sqrt{p^2+3})$.
  2. **Sharp Isolated Minimum $i_2 = \frac{1}{2}\log 2$ for Totally $2$-Adic Integers (`thm:i2`):**
     Choosing $f_1(x)=x$, $f_2(x)=x^2-1$, $f_3(x)=x^4+3x^2+4 = (x^2+x+2)(x^2-x+2)$ with weights $\boldsymbol{t} = (\frac{11}{30}, \frac{3}{10}, \frac{1}{3})$ gives $2$-adic valuation infimum $m_2 \ge \frac{47}{60}$ across all four $2$-adic congruence regimes and weighted error $E = \frac{1}{24}\log 64 = \frac{1}{4}\log 2$, proving $h(\alpha) \ge (\frac{47}{60} - \frac{1}{4})\log 2 = \frac{8}{15}\log 2$ outside $\{0, \pm 1, \pm \frac{1 \pm \sqrt{7}i}{2}\}$, isolating the true minimum $i_2 = \frac{1}{2}\log 2$.
  3. **Splitting Separating $n_5 < u_5$ for Totally $5$-Adic Units (`prop:u5`, `lem:A1`, `lem:A2`):**
     Using $f_1(x)=x^4-1$ and $f_2(x)=(x^4-1)(2x^4+3)(3x^4+2)(9x^8+7x^4+9)$ with rational weights $(\frac{3}{7}, \frac{4}{7})$ guarantees $v_5(f_2(x)) \ge 6$ across every unit residue $x^4 \equiv 1 + 5u \pmod{25}$, proving $m_5 \ge \frac{3}{28} + \frac{24}{140} = \frac{39}{140}$ and $u_5 > 0.26923 > \frac{\log 5}{6} \ge n_5$.
- **Artifacts:**
  - Exact $p$-adic valuation & rational simplex verifier: `verify_totally_padic_weighted_heights.py`
  - Zero-axiom Lean 4 formalization: `TotallyPadicWeightedHeights.lean`
