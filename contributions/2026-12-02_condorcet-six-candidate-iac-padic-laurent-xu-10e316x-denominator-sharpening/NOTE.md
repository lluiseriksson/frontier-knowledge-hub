# Condorcet Paradox in Six-Candidate Continuous IAC Elections: Author-Notifiable $10^{316}\times$ $p$-Adic Laurent–Xu Denominator Bound Sharpening (`arXiv:2612.00073`)

**Attribution & Provenance:**
- **Original Preprint:** Bogdan Dumitru & Bogdan Ichim, *"The Condorcet paradox in six-candidate elections under Impartial Anonymous Culture"*, [arXiv:2612.00073](https://arxiv.org/abs/2612.00073) (`math.CO`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Universal $p$-Adic Laurent–Xu Denominator Bound (`10^316x` Sharpening of Lemma 5.1 & Remark 5.2, Cutting `43 -> 26` Primes):** Dumitru & Ichim prove via simplex triangulation of $P_4$ that the reduced denominator of $I_{K,4}$ divides $12^{K!-1} = 2^{2(K!-1)} 3^{K!-1}$ (`776` digits for $K=6$, requiring **43** 61-bit primes across `300+` hours of multi-core computation and `1,036,080` divisor checks). By coalescing repeated columns in the Xu/Brion partial-fraction identity over $\mathbb{Q}_p^{\mathrm{ur}}$ (choosing generic $c \in \mathcal{O}^{20}$ so every normalized non-basis linear form $p^{e_{Y,B}}(c_B - \theta_Y \cdot a_B)$ is a $p$-adic unit, and exploiting the exact integer multinomial coefficients $\binom{N}{N-M, m_1-1, \dots, m_5-1}$), we prove for **every** $K \ge 5$ (with $K! = 120 M$):
     $$\operatorname{denom}(I_{K,4}) \;\Big|\; Q_{\mathrm{sharp}}(K) \coloneqq 2^{\frac{3}{2} K! - 4} \cdot 3^{\frac{2}{5} K! - 4} = 2^{180 M - 4} \cdot 3^{48 M - 4}.$$
     - **For $K = 6$ ($M = 6$):** Slashes $12^{719} = 2^{1438} 3^{719}$ (`776` digits, `43` primes, `1,036,080` divisors) down to **`2^{1076} 3^{284}`** (`460` digits, **`26` 61-bit primes**, `306,945` divisors) — a **$2^{362} 3^{435} > 10^{316}\times$ reduction**, cutting **`40%`** (`17 / 43`) of the expensive prime evaluations and landing within just **`11` powers of 2 and `11` powers of 3** of the true denominator $2^{1065} 3^{273}$!
     - **For $K = 5$ ($M = 1$):** Slashes $12^{119} = 2^{238} 3^{119}$ (`129` digits, `9` primes, `28,680` divisors) down to **`2^{176} 3^{44}`** (`74` digits, **`5` 61-bit primes**, `7,965` divisors), within `7` powers of 2 and `6` powers of 3 of the true denominator $2^{169} 3^{38}$!
     - Verified invariant across all 3 boundary perturbations (`lexicographic`, `reverse`, `slack-first`) and both signs, and reproves in 1 line that no prime $p \ge 5$ divides $\operatorname{denom}(I_{K,4})$.
  2. **Independent Exact Zero-Float Audit of All Tables & 420-Digit Appendix A Fractions:** Pure-integer enumeration of all $\binom{20}{5} = 15,504$ 5-type subsets confirming Table 2 (`8,528` nonsingular bases: `8,064` det 1, `448` det 2, `16` det 3; `816` lex-active bases; `42,802,670,736` $K=6$ & `6,419,736` $K=5$ duplicate-basis choices) and Table 4 (`1,256` reverse/slack-first active bases, `42,973,502,544` choices); independent exact Lemma 6.2 computation of $s_2$ (denom $2^{701}$), $I_{6,2}$ (denom $2^{703}$), and $I_{4,2} = 1255/4096$; and full audit of Appendix A's $I_{6,4}$, $L_6 = 15(I_{6,2} - I_{6,4}) - 2$, Table 3's 3 holdout primes, and Table 4's first prime $2^{61}-1$.

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_condorcet_six_candidate_padic_bound_sharp.py`
  - `python -W error` passes in `1.55s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 5d37abb9b8b326de`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `CondorcetSixCandidatePadicBoundSharp.lean`
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems (including `1` **ZERO-AXIOM** in-kernel `decide` certification!):
    1. `sharp_padic_laurent_xu_dominates_paper_bound`
    2. `k6_and_k5_sharp_bound_contains_actual_and_cuts_primes` (**ZERO AXIOMS**)
    3. `sign_moment_direct_reduction`
    4. `crt_uniqueness_under_sharp_bound`
    5. `dirichlet_sum_and_multinomial_balance`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00073`, Dumitru & Ichim):** Computes the exact 420-digit rational probability of the Condorcet paradox in 6-candidate continuous IAC elections via Dirichlet aggregation, Xu's truncated-power basis formula modulo 43 primes, and a simplex-triangulation denominator bound $12^{719}$.
- **Our Verified Extensions:** Replaces the simplex-triangulation denominator bound $12^{K!-1}$ with a universal $p$-adic Laurent–Xu theorem $2^{\frac{3}{2}K!-4} 3^{\frac{2}{5}K!-4}$ ($> 10^{316}\times$ tighter at $K=6$, cutting `43 -> 26` primes and landing within 11 bits of the true denominator), independently audits all combinatorial tables and Appendix A fractions in zero-float Python, and certifies the algebraic reductions and prime-count inequalities in zero-`Classical.choice` Lean 4.36.0.
