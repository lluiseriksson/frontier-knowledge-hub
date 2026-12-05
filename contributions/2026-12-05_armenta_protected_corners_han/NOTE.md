# Protected Corners and a Trichotomy for Han's Conjecture (arXiv:2607.20849)

- **Author:** Marco Armenta, *Protected corners and a trichotomy for Han's conjecture*, arXiv:2607.20849 (`math.RT`, `math.KT`, `math.RA`).
- **Core Results:**
  1. **$K_0$ Syzygy–Cartan–Ext Identity & Syzygy-Return Criterion (`Lemma lem:K0`, `Theorem thm:criterion`, `Corollary cor:bn`):** For every finite-dimensional algebra $\Lambda = kQ/I$, the Cartan matrix $C$, Ext matrices $C^{(n)}$, and syzygy dimension matrices $S_n$ ($S_0 = I$, $S_1 = C - I$) satisfy
     $$S_n + S_{n+1} = C^{(n)} C, \qquad E_m C = I + (-1)^m S_{m+1}, \qquad \dim_k B_n(\Lambda) = \operatorname{tr}(S_n) + \operatorname{tr}(S_{n+1}).$$
     $\Lambda$ has infinite $+$ global dimension (survives $\mathrm{Gap\ A}$) iff some vertex $x$ satisfies $e_x \Omega^n(S_x) \neq 0$ infinitely often.
  2. **Protected Corner & Three-Vertex Trichotomy (`Theorems thm:protectedcorner, thm:scc, thm:trichotomy, thm:gluing`):** Reduces Gap-A failures to strongly connected quivers on $\ge 3$ vertices; proves any protected corner $x$ ($y\Lambda x = 0$ for external in-neighbors, $\Gamma_x \neq k$) embeds $\mathrm{Ext}^n_{\Gamma_x}(k,k) \hookrightarrow \mathrm{Ext}^n_\Lambda(S_x, S_x)$ (extending Liu–Morin's conjecture), eliminating the all-infinite three-vertex case and classifying the two-infinite case as a *mutual dumbbell* $\Lambda_x \times_k \Lambda_w$.
  3. **Cyclic $\chi$-Law (`Theorem thm:chi` & `Corollary cor:budget`):** Any $\Lambda$ with $\mathrm{HH}_n(\Lambda) = 0$ ($n > N$) satisfies $\sum_{i=0}^N (-1)^i \dim \mathrm{HH}_i(\Lambda) = \dim \mathrm{HP}_0 - \dim \mathrm{HP}_1$ ($= v$ in $\mathrm{char}\,0$).
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_armenta_protected_corners_han.py`) testing exact $v \times v$ quiver Cartan matrices ($v = 2, 3, 4$, Nakayama algebras & $kA_n$ paths), proving $S_n + S_{n+1} = C^{(n)} C$, alternating sum $E_m C = I + (-1)^m S_{m+1}$, trace identity $\dim B_n = \operatorname{tr}(S_n) + \operatorname{tr}(S_{n+1})$, and dumbbell Cartan determinant nonvanishing.
  - Axiom-free Lean 4.36.0 formalization (`ArmentaProtectedCornersHan.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
