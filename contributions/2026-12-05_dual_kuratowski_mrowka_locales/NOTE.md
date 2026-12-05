# Cycle #507 — A Dual Kuratowski–Mrówka Theorem for Locales (`arXiv:2611.37392`)

- **Paper:** *A dual Kuratowski--Mrówka theorem for locales* (`arXiv:2611.37392`)
- **Author:** Igor Arrieta (UPV/EHU, Bilbao)
- **Target Definitions, Lemmas & Theorems Verified:**
  1. **Heyting Frames, Open/Closed Sublocales & Fitting Operator (`ssect.locale`, `sect.dualcls`):**
     - Open sublocales $\mathfrak{o}(a) = \{a \to b \mid b \in L\}$ and closed sublocales $\mathfrak{c}(a) = \newuparrow a$ form Boolean complements in $\mathsf{S}(L)$, with $\mathfrak{o}(a) \cap \mathfrak{o}(b) = \mathfrak{o}(a \wedge b)$ and $S^\circ = \bigcap_{S \subseteq \mathfrak{o}(a)} \mathfrak{o}(a)$.
     - Fitting $(-)^\circ$ is a monotone, inflationary, idempotent, weakly hereditary closure operator (`def.closure.op`), and Booleanization $\mathcal{B}_L = \{a^* \mid a \in L\}$ satisfies $a^{***} = a^*$ in any Heyting frame.
  2. **Fitted Disjoint Joins & Frobenius Openness (`fitted.disjoint`, `open.surj`):**
     - `fitted.disjoint`: joins of fitted sublocales $S_n \subseteq \mathfrak{o}(a_n)$ separated by pairwise disjoint opens ($\mathfrak{o}(a_n) \cap \mathfrak{o}(a_m) = \mathsf{O}$) remain fitted.
     - Frobenius identity $f_!(f^*(b) \wedge a) = b \wedge f_!(a)$ implies $f_!$ surjective (and hence $f_*$ localic surjection) whenever $f_!(1) = 1$.
  3. **Artin Glueing $\mathrm{Gl}(\lambda)$ & Explicit Heyting Implication (`basic.artin`, `artinglueing`):**
     - $\mathrm{Gl}(\lambda) = \{(n, h) \in N \times H \mid n \le \lambda(h)\}$ is a frame with exact Heyting operation $(n, h) \to (n', h') = ((n \to n') \wedge \lambda(h \to h'),\, h \to h')$ for meet-preserving $\lambda : H \to N$, and projection adjoint $p_{N*}(n) = (n, 1)$.
  4. **Classical Semi-Irreducibility & Irreducible Frame Lemma (`lemma.irred`, `MAINRESULT`):**
     - On irreducible $L$ ($a \wedge b = 0 \implies a = 0 \lor b = 0$), $D \to (1 \oplus b) = 1 \oplus [(\bigvee_{(c,d) \in D, c \neq 0} d) \to b]$, yielding Dube's finite-irreducible-join characterization of $\mathcal{F}$-compactness.

## Source Typos Identified in `fcompo2026.tex`
- **Line 271:** Stray character `t` in `described as t \iota_{i_0}`.
- **Line 390:** Stray ordinal symbol `º` in `f[S]^\circº`.
- **Line 645:** Typo `because do does each` (`so does`).
- **Line 749:** Typo `\llbracket f^*(s_X)(\iota(m)) = a \rrbracket` instead of `= b`.
- **Line 764 (footnote):** `dedidable equality` (`decidable`).

## Verification Artifacts
- Pure-stdlib finite Heyting/sublocale/fitting/Artin-glueing verifier: [verify_dual_kuratowski_mrowka_locales.py](verify_dual_kuratowski_mrowka_locales.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [DualKuratowskiMrowkaLocales.lean](DualKuratowskiMrowkaLocales.lean)
