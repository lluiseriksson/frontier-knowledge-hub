# Special Values & Laxton-Group Congruences of Lucas Zeta Functions (`arXiv:2611.40834`)

- **Paper:** Iwao Kimura (University of Toyama), *On Lucas zeta functions and Laxton groups* (`arXiv:2611.40834`).
- **Core Number-Theoretic Mechanisms Formalized:**
  1. **Laxton Group Multiplication & Binary Form Factorization (`prop:trace`, `cor:zetaprod`, `thm:negval`, `cor:negform`):**
     Representing solutions to $w_{n+2} = P w_{n+1} - Q w_n$ via $w_1 - w_0 t \in R[t]/(t^2 - Pt + Q)$ equips invertible classes with the Laxton group $\mathcal{G}_R(f)$ and homomorphism $\lambda_w = B_w/A_w$, where $A_{v*w}=A_v A_w$ and $B_{v*w}=B_v B_w$. At non-pole negative integers $-m$, $\zeta_w(-m) = H_m(A_w, B_w) + E_w(m)$ cleanly splits into the homogeneous degree-$m$ form $Z_w(m) = H_m(A_w, B_w)$ and a residual residue-pole term $E_w(m) = (A/\sqrt{d})^m (-1)^{i-m} \frac{m!(i-m-1)!}{i!} \frac{(-\lambda)^i}{\log \theta_1}$ when $\beta_i = \theta_1^{m-i}\theta_2^i = 1$ occurs for $i > m$ (correcting Kamano and falsifying reducible rationality extensions).
  2. **Divided-Difference $p$-Integrality (`lem:gamma`, `prop:residues`):**
     Under irreducible $f$ ($d$ nonsquare) with $p \nmid \mathrm{N}(1 - \beta_i)$, rewriting $H_m(X, X - \sqrt{d}\,Y)$ via divided differences of $\omega(x) = (1 - \kappa x)^{-1}$ cancels all $d^{-m/2}$ factors: $\gamma_j = (\sqrt{d})^{-(m-j)} \Delta^{m-j} g_j \in \mathcal{O}_{\mathfrak p}$, establishing $Z_w(m) \in \mathbb{Z}_{(p)}$ even for ramified primes $p \mid d$ (e.g. $p=5$ for Fibonacci $\zeta_{\mathcal F}(-1) = -1$).
  3. **Fermat-Type Laxton Power Congruences & $p$-Adic Interpolation (`thm:congruence`, `cor:fermat`, `lem:laxtonpower`):**
     With $\delta_p = (d/p)$ and $\tau_w \in \{1, \mathrm{N}(A_w), w_1 - w_0 P/2\}$, every sequence $w$ satisfies $w^{*(p-\delta_p)p^e} \equiv \tau_w^{p^e} \mathcal{F} \pmod{p^{e+1}}$ and $H_m(A_w^k, B_w^k) \equiv H_m(A_w^{k'}, B_w^{k'}) \pmod{p^{e+1}}$ up to $\tau_w$ whenever $k \equiv k' \pmod{(p-\delta_p)p^e}$, yielding $p$-adic Lipschitz interpolation in the Laxton exponent $k$.
- **Artifacts:**
  - Exact quadratic-field & Laxton-ring verifier: `verify_lucas_zeta_laxton_groups.py`
  - Zero-axiom Lean 4 formalization: `LucasZetaLaxtonGroups.lean`
