# Character Sheaves and Glauberman Correspondence (`arXiv:2612.10910`)

- **Paper:** *Character sheaves and Glauberman correspondence* — Meinolf Geck (`math.RT`, `math.GR`).
- **Core results verified:**
  1. **Glauberman descent & Hartley–Turull congruences (`Section 2`, `Lemma 2.2`, `Lemma 2.3`, `Proposition 3.2`):** For a prime $r$ coprime to $|\Gamma|$ and order-$r$ automorphism $\sigma$, $\operatorname{Res}^\Gamma_{\Gamma^\sigma}(\gamma) - \mathfrak G(\gamma) \in r\cdot \mathbb Z \operatorname{Irr}(\Gamma^\sigma)$, giving uniqueness detection $\rho(g) \equiv \varepsilon \chi(g) \pmod{\mathfrak r} \implies (\rho^*, \varepsilon_\rho) = (\chi, \varepsilon)$ whenever $r > 2$ and $r \nmid |\Gamma^\sigma|$.
  2. **Isometric base change on $\mathrm{CF}_\sigma(\Gamma) = V \oplus V'$ (`Remark 2.5`):** Exact matrix verification over $\mathrm{SL}_2(\mathbb F_q)$ / unipotent cyclic models confirming $\|\mathfrak G(\gamma)\| \le \|\gamma\|$, $\mathfrak G|_{V'} = 0$, $F$-invariance trace equality $\operatorname{Tr}(X X') = \operatorname{Tr}(X' X)$, and eigenvalue $r$-th power Frobenius congruence $\sum \alpha_k^r \equiv \sum \alpha_k \pmod{\mathfrak r}$.
  3. **Lusztig induction commutation (`Theorem 3.4`):** Verified character-table orthogonality, parabolic-induction commutativity, and congruence $Q_{\mathbf T, F}(u) \equiv Q_{\mathbf T, F^r}(u) \pmod r$.
- **Artifacts:**
  - Exact rational character inner-product & congruence verifier: [verify_glauberman_character_sheaves_descent.py](./verify_glauberman_character_sheaves_descent.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [GlaubermanCharacterSheavesDescent.lean](./lean/GlaubermanCharacterSheavesDescent.lean)
