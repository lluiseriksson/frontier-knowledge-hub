# Dense Ideals in Forcing Extensions of Nairian Models (`arXiv:2611.28226`)

- **Paper:** Rahman Mohammadpour and Grigor Sargsyan, *Dense ideals in forcing extensions of Nairian models* (`arXiv:2611.28226`).
- **Core Set-Theoretic & Forcing Mechanisms:**
  1. **Generalized $\Theta_X$-Regularity & $\mathrm{Col}(\omega, X_\infty)$ Preservation (`lem:reg-cof`, `lem:theta-preserved`, `cor:omega1-computation`):**
     For $\Theta_X = \sup\{\alpha : \exists f : X \twoheadrightarrow \alpha\}$, $\Theta_X$ is regular iff no $f: X \to \Theta_X$ is cofinal. Under $\Theta_{X_\infty}^V$ regular and $\mu/g$ satisfying Łoś's property over $V$, collapsing $X_\infty$ makes every $\alpha < \Theta_{X_\infty}^V$ countable while boundedness of $\mathrm{Col}(\omega, X_\infty)$-names ensures
     $$\omega_1^{M_g} = \Theta_{X_\infty}^V = \omega_1^{V[g]}.$$
  2. **Weak Comeagerness, Finite Tuple Normality & $\mu$-Uniformization (`lem:normality-fin`, `lem:generalized-baire-property`, `prop:los-property`):**
     Under a fine countably-complete supercompactness measure $\mu$ on $\mathcal{P}_{\omega_1}(S)$:
     - Normality on bounded-length finite sequences extends by induction on tuple length $\iota < \omega$ (`lem:normality-fin`), pinning a single extension $q \in S^{<\omega}$ across $U' \in \mu$.
     - Generalized Baire Dichotomy (`lem:generalized-baire-property`): either $A$ is weakly comeager below $p$ w.r.t. $\mu$, or $S_\infty \setminus A$ is weakly comeager below some $q \le p$.
     - $\mu$-Uniformization (`def:mu-uniformization`, `prop:los-property`) selects a partial choice function $S \subseteq R$ weakly comeagerly below $p' \le p$, proving the existential step of Łoś's theorem for $\mathrm{Ult}(V, \mu/g)$.
  3. **Nairian $\mathscr{H}$-Hierarchy & $\mathbb{Q}^{\textsf{ac}}$ Cardinal Spacing (`def:nairian-hierarchy`, `thm:forcing-choice`):**
     For $M \models \mathsf{NT}_{\mathrm{base}}$ (Axiom of Harmony + Reflection), full-support iteration $\mathbb{Q}^{\textsf{ac}}$ restores $\mathsf{ZFC}$ + GCH $2^{\eta_{\alpha+\beta}} = \eta_{\alpha+\beta}^+$ with two-regime successor jumps: $\eta_{\alpha+\beta+1} = \eta_{\alpha+\beta}^+$ at $\beta=0$ or successor $\beta$, versus $\eta_{\alpha+\beta}^{++}$ at nonzero limits.
- **Artifacts:**
  - Exact tree/measure/uniformization verifier: `verify_nairian_dense_ideals.py`
  - Zero-axiom Lean 4 formalization: `NairianDenseIdeals.lean`
