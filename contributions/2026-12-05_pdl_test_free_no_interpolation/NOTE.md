# Test-Free Propositional Dynamic Logic Lacks Craig Interpolation (`arXiv:2611.16759`)

- **Paper:** Malvin Gattinger (ILLC, University of Amsterdam), *Propositional Dynamic Logic without tests does not have Craig Interpolation* (`arXiv:2611.16759`).
- **Source inspected:** `main.tex` (`1-490`)
- **Core Logical & Formal Results:**
  1. **Explicit Interpolation Counterexample (`Gamma1 ; Gamma2`):**
     $$\Gamma_1 := \{ s,\ [a^*]((p \land s) \to (\langle a\rangle\top \land [a]s)) \},\qquad \Gamma_2 := \{ [a^*](q \to p),\ [a^*](\langle a\rangle q \to q),\ \langle a^*\rangle(q \land [a]\bot) \}.$$
     - Common vocabulary is $\mathrm{voc}(\Gamma_1) \cap \mathrm{voc}(\Gamma_2) = \{a, p\}$.
     - $\Gamma_1 \cup \Gamma_2$ is unsatisfiable (`Lemma l:unsat`), so $\bigwedge\Gamma_1 \to \neg\bigwedge\Gamma_2$ is valid. Full PDL with tests admits the interpolant `[{(p?; a)}*](p -> <a> top)`.
     - **No test-free interpolant exists**, settling the open fragment question left by Borzechowski et al. (2026) and generalizing Studer's non-interpolation result for `K + *`.
  2. **Execution-Length Semantics & Semilinear Sets (`d:excLen`, `l:testFreeSemiLinear`):**
     Single-program test-free programs $\alpha$ induce semilinear execution-length languages $L(a)=\{1\}$, $L(\alpha;\beta) = L(\alpha)+L(\beta)$, $L(\alpha\cup\beta) = L(\alpha)\cup L(\beta)$, $L(\alpha^*)=\langle L(\alpha)\rangle^*$, yielding $w \models [\alpha]\phi \iff \forall n\in L(\alpha), \forall v\ (w R_a^n v \implies v \models \phi)$ and distinguishing $\{0\}$ / $\{0,2\}$ (every $0 \in L(\alpha)$ entails a positive period $p \mathbb N \subseteq L(\alpha)$).
  3. **Bisimulation & Bounded-Depth Agreement on $\mathcal{M}_{\mathcal{G}}$ (`d:MG`, `l:chainBisim`, `l:depthEquiv`):**
     On $W = \{m, u\} \cup \{v_i, w_i : i \in \mathbb N\}$, $Z = \mathrm{id} \cup \{(w_i, v_i)\}$ is an $\{a, p\}$-bisimulation while $\mathcal{M}_{\mathcal{G}}, m \models \Gamma_1$ and $\mathcal{M}_{\mathcal{G}}, v_j \models \Gamma_2$. Exact $n$-step reachability shows $m \equiv_j^{\{a,p\}} v_j$ for every $j \in \mathbb N$, refuting any test-free interpolant of finite shallow modal depth $j$.
- **Artifacts:**
  - Exact model-checker & reachability verifier: `verify_pdl_test_free_no_interpolation.py`
  - Zero-axiom Lean 4 formalization: `PdlTestFreeNoInterpolation.lean`
