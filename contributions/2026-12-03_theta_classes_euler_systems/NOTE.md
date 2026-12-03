# Theta Classes on Modular Curves and Euler Systems I: Constructions (`arXiv:2612.00677`)

- **Paper:** Ashay Burungale (UT Austin) and Marco Sangiovanni Vincentelli (Columbia), *Theta classes on modular curves and Euler systems I: Constructions*, `arXiv:2612.00677` (`math.NT`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_theta_classes_euler_systems.py` (`OVERALL: ALL PASS`, `103 ms`, SHA-256 `62cb9d99f1a49de6b5369e503982e09859a9ce48f67cdc048645a147f9c40898`)
  - Deterministic certificate: `certificates/theta_classes_euler_systems_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/ThetaClassesEulerSystems.lean` (`20/20` theorems, `2.80 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` axiom-free `[]`)

## Key Verified Results

1. **Exact Partial Weight-2 CM Theta Series, Inert Annihilation, $U_p$-Eigenvalues & Gauss-Sum Root Number (`Intro Thm A`, `Eq. 1.1.0.a`, `App. A.2`, `T1–T9`, Check 1):**
   - Verified `Eq. (1.1.0.a)` injectivity $\mathcal{O}_{\mathcal{K}}^\times \hookrightarrow (\mathcal{O}_{\mathcal{K}}/\mathfrak{p})^\times$ for $\mathcal{K} = \mathbb{Q}(i), p = 5 = (2+i)(2-i)$ (`T1`, axiom-free `[]`), $\mathcal{K} = \mathbb{Q}(\sqrt{-3}), p = 7 = (3+\omega)(2-\omega)$ (`T2`, axiom-free `[]`), and universally for odd primes (`T3`).
   - Computed exact integral $q$-expansions of $\prescript{}{\mathcal{O}}{\vartheta}_{\mathfrak{p}}$ up to $q^{120}$ ($\mathbb{Z}[i], p = 5$) and $q^{90}$ ($\mathbb{Z}[\omega], p = 7$): verified CM annihilation $a_\ell = 0$ for EVERY inert rational prime (`T6–T7`), exact $U_p$-eigenform action $U_5 \vartheta(\chi) = (-2 + i)\vartheta(\chi)$ (`T8`) and $U_7 \vartheta(\chi) = (1 - 2\omega)\vartheta(\chi)$, exact Gauss-sum norm $|G(\epsilon_\chi)|^2 = 5$ in $\mathbb{Q}(\zeta_5)$, and `Lemma A.2.6` dual-character infinity type + Weil root-number identity $|W(\chi)|^2 = 1$ (`T9`).

2. **Exact Siegel-Unit / Kato Eisenstein Series Identity in $\mathbb{Q}(\zeta_N)\llbracket q^{1/N} \rrbracket$ (`Prop. 2.1.2`, `App. A.1`, `T16–T18`, Check 2):**
   - Verified term-by-term with exact cyclotomic arithmetic over $\mathbb{Q}(\zeta_N)$ ($N = 3, 4, 5, 6$, all $1 \le a < N, 0 \le b < N$, up to $q^{24/N}$) the exact logarithmic derivative identity $-q \frac{d}{dq} \log g_{\alpha, \beta}(q) = F(\alpha, \beta)(q)$, constant-term symmetry $\zeta((N-a)/N, -1) = \zeta(a/N, -1)$ (`T16`), exact divisor bijection (`T17`), and $24 \mid (c_\circ^2 - 1)$ for $(c_\circ, 6) = 1$ clearing the $1/12$ denominator in $c_\circ$-smoothed Siegel units (`T18`).

3. **Exact `Theorem 1.5.1` (`thmStructureCMMain`) Integral $p$-adic Hodge Denominator Cancellation (`T10–T11`, Check 3):**
   - Formalized universally for all odd $p \ge 3$ and any integer valuation $k \in \mathbb{Z}$ that the Coleman–Voloch factor $\varpi$ reduces the denominator from $\varpi^{-(p-1)}$ to $\varpi^{-(p-2)}$, giving $k(p - 1) \ge -(p - 2) \implies k \ge 0$ (integrality via saturation in $\breve{\mathbb{Q}}_p$), whereas omitting $\varpi$ allows $k = -1$ (sharpness!).

4. **Exact `Theorem 1.5.2` (`thmCMThetaLifting`) Inertia-Splitting & Exceptional $i = p - 2$ Operator Algebra (`T12–T15`, `T19–T20`, Check 4):**
   - Formalized the nonexceptional idempotent $e_+ = (a - 1)^{-1}(\sigma_0 - I)$ (`T12`, $e_+^2 = e_+$, $(\sigma_0 - I)(I - e_+) = 0$), the unique exceptional index $(i + 1) \equiv 0 \pmod{p-1} \iff i = p - 2$ (`T15`), the integral exceptional operator $P = a I - \sigma_0$ killing $F^+$, acting as $\pi = a - 1$ on $F^-$, and satisfying $(\sigma_0 - I) P = 0$ identically over $\mathbb{Z}[a, c]$ (`T13`), irregular weight-one two-theta lifting via divided difference $(b_1 - b_2)/\pi$ (`T14`), abelian inertia propagation (`T19`), and `Theorem B` Euler-system level LCM divisibility (`T20`).
