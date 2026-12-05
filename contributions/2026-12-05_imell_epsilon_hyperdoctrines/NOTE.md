# Cycle #502 — Hyperdoctrines for First-Order IMELL with Hilbert's Epsilon (`arXiv:2611.38919`)

- **Paper:** *First-order Intuitionistic Multiplicative Linear Logic with Hyperdoctrines and Hilbert's Epsilon* (`arXiv:2611.38919`)
- **Authors:** Loïc Allègre, Fabio Pasquali, Christian Retoré
- **Target Definitions & Propositions Verified:**
  1. **MLL phase structure $(M, \cdot, \le)$ with $M = \{0\} \cup \{2^{-n} \mid n \in \mathbb{N}\} \subset \mathbb{Q}$:**
     - Exact residuation adjunction $a \cdot b \le c \iff a \le (b \multimap c)$ where $u \multimap v = \min(1, v/u)$ ($u \neq 0$) and $0 \multimap v = 1$.
     - Monoidal laws (associativity, commutativity, unit $1 = 2^0$, absorbing $0$, monotonicity of $\cdot$ and antitonicity/monotonicity of $\multimap$, modus ponens $(a \multimap b) \cdot a \le b$).
  2. **Exponential comonad $!$ on $M$ and $M^\omega$:**
     - $!u = 1$ if $u = 1$ else $0$ satisfies the three IMELL comonad inequalities $!u \le 1$, $!u \le u$, $!u \le !u \cdot !u$, idempotence $!!u = !u$, and multiplicativity $!(u \cdot v) = !u \cdot !v$, while $M^\omega$ separates truth values via countably many coordinate exponentials.
  3. **Existence of $\epsilon$-witnesses vs failure of dual $\tau$-witnesses (Conclusion, lines 290–300):**
     - Any non-empty subset $S \subseteq M$ has a finite upper antichain above any non-zero element, so $\sup S = \max S \in S$ is always attained (yielding existential witness arrows $\epsilon_\phi : X \to Y$ in $P_U$ satisfying $\exists y\,\phi \le P(\langle \mathrm{id}_X, \epsilon_\phi \rangle)(\phi)$).
     - Conversely, $S = \{2^{-n} \mid n \in \mathbb{N}\} \subseteq M$ has $\inf S = 0 \notin S$, so $\forall$-witnesses $\tau$ cannot generally be realized.
     - Linear negation collapse: $\chi \multimap 0 = 0$ for every $\chi \neq 0$ and $0 \multimap 0 = 1$.

## Source Observations / Typos Caught
- **Residuation operand order typo (line 225):** The draft writes $\llbracket A \multimap B \rrbracket = \llbracket B \rrbracket \multimap \llbracket A \rrbracket$, which swaps the arguments relative to line 226's adjunction $(a \otimes b) \le c \iff a \le (b \multimap c)$ (with $u \multimap v = \min(1, v/u)$): swapped $\llbracket B \rrbracket \multimap \llbracket A \rrbracket$ violates modus ponens at $(\llbracket A \rrbracket, \llbracket B \rrbracket) = (1, 1/2)$, whereas $\llbracket A \rrbracket \multimap \llbracket B \rrbracket$ satisfies modus ponens universally across $M$ and $M^\omega$.
- **Delimiter typo (line 225):** `\llbracket \textbf{1} \llbracket = 1` instead of `\llbracket \textbf{1} \rrbracket = 1`.

## Verification Artifacts
- Pure-stdlib exact `Fraction` verifier: [verify_imell_epsilon_hyperdoctrines.py](verify_imell_epsilon_hyperdoctrines.py)
- Zero-axiom Lean 4.36.0 proof (`20` theorems): [ImellEpsilonHyperdoctrines.lean](ImellEpsilonHyperdoctrines.lean)
