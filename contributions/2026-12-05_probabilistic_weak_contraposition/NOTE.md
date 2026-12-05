# Cycle #501 — Probabilistic Weak Contraposition (`arXiv:2611.39500`)

- **Paper:** *Probabilistic Weak Contraposition* (`arXiv:2611.39500`)
- **Authors:** Lydia Castronovo, Giuseppe Sanfilippo, Niki Pfeifer
- **Target Theorems & Formulas Verified:**
  1. **Coherence characterization of conditional Weak Contraposition (`THM:WC1`, `THM:WC`, `EQ:LB&UB`, `EQ:LB&UBWITHH`):**
     For logically independent events $A, B, H$ ($A \wedge H \neq \emptyset$, $\neg B \wedge H \neq \emptyset$) and coherent $(x, y) = (P(B \mid A \wedge H),\, P(\neg B \mid H)) \in [0, 1]^2$, the coherent extensions $z = P(\neg A \mid \neg B \wedge H)$ form the closed interval $[z'(x, y),\, z''(x, y)]$ where:
     $$z'(x, y) = \begin{cases} \dfrac{x + y - 1}{x y} = 1 - \dfrac{1 - x}{x} \cdot \dfrac{1 - y}{y}, & x + y > 1, \\ 0, & x + y \le 1, \end{cases} \qquad z''(x, y) = 1.$$
  2. **Monotonicity and Interval-Valued Weak Contraposition (`THM:IWC`):**
     $z'(x, y)$ is non-decreasing in both $x$ and $y$, so premises $(x, y) \in [x_1, x_2] \times [y_1, y_2] \subseteq [0, 1]^2$ yield the coherent interval $[z'(x_1, y_1),\, 1]$.
  3. **Probabilistic validity (`EQ:WCtop`, `EQ:WCwithH`, `REM:PvalWC`) and coherence collapse under full Contraposition:**
     Setting $x = 1, y > 0$ gives $z'(1, y) = 1$; under full Contraposition ($P(\neg A \mid \neg B) = P(B \mid A)$) plus $(B \mid A, \neg B)$, extreme $x + y \le 1$ allows $z = 0$ independently of $y > 0$, whereas System P weak contraposition holds with $z' = 1$ at $x = 1, y > 0$.
  4. **Iterated Conditionals and Compound Prevision (`THM:IteratedWC`, `COR:WCITER`):**
     Given $\mu = \mathbb{P}[(B \mid K) \mid (A \mid H)] \in [0, 1]$ and $y = P(\neg B \mid K) \in [0, 1]$, every coherent prevision $\nu = \mathbb{P}[(\neg A \mid H) \mid (\neg B \mid K)]$ satisfies $\nu \in [\nu'(\mu, y), 1]$ with $\nu'(\mu, y) = z'(\mu, y)$, and the compound random quantity $(\neg A \mid \neg B) \mid ((B \mid A) \wedge \neg B)$ reduces identically to $1$ on positive-probability atoms.

## Source Typos / Observations
- In Table 1 caption (`smps2026_CPS_Revised.tex`, line 269), `(resp., x=P(\no{B}|H))` has `x=` where the paper's notation has `y=P(\no{B}|H)`.
- In line 373 (`COR:WCITER`), `\mathbb{P}[(\no{A}|H)|(\no{B}|K))]` has an unmatched closing parenthesis `)` inside the square bracket.

## Verification Artifacts
- Exact zero-float rational/de Finetti simplex verifier: [verify_probabilistic_weak_contraposition.py](verify_probabilistic_weak_contraposition.py)
- Zero-axiom Lean 4.36.0 proof (`20` theorems): [ProbabilisticWeakContraposition.lean](ProbabilisticWeakContraposition.lean)
