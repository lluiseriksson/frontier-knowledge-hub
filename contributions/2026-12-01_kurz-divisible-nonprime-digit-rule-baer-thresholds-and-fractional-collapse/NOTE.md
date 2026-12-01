# Non-Prime-Field Digit-Rule Obstructions, Sharp Baer/Cube Planar Thresholds, and Fractional-Divisibility `(1, 1)`-Collapse for Divisible Additive Codes (`arXiv:2611.41770`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** Sascha Kurz, *Divisible additive codes* (`arXiv:2611.41770`, Open Problem #2, Section 3 & Appendix `app_p5`)

## 1. Executive Summary

In `arXiv:2611.41770`, Kurz proves a complete digit rule (`Theorem thm_digit_rule`) over prime fields $\mathbb{F}_2$ and $\mathbb{F}_3$ characterizing cardinalities $n = \sum_{i=0}^r c_i s_i$ for which every $p^r$-divisible multiset of points is canonical ($c_r \ge 0$ and $c_i + c_{i+1} \le p - 1$), shows via the projective triangle (`Proposition prop_triangle`) that the rule fails over $\mathbb{F}_p$ ($p \ge 5$) at $c_i \ge (p+1)/2$, $c_{i+1} \ge 1$, and poses **Open Problem #2**: *"Find a digit rule for $p \ge 5$ and for non-prime fields."*

We resolve the non-prime-field obstruction side across **all** non-prime finite fields $\mathbb{F}_q$ ($q = p^f$, $f \ge 2$, including characteristics $p \in \{2, 3\}$) and **both** full-field ($\Delta = q^r$, $b = 0$) and fractional-exponent ($\Delta = p^{af - b}$, $b > 0$) divisibilities:

1. **Universal Trace-Rédei Dual Obstruction ($\Delta = q^r$, $b = 0$):**
   For every non-prime field $\mathbb{F}_q$ ($q = p^f, f \ge 2$) and every proper divisor $e \mid f$ ($1 \le e < f$), the generalized $\mathbb{F}_{p^e}$-trace Rédei blocking set
   $$B_{q,e} = \{(1, x, \mathrm{Tr}_{q/p^e}(x)) : x \in \mathbb{F}_q\} \cup \{(0, 1, \mathrm{Tr}_{q/p^e}(z)/z) : z \in \mathbb{F}_q^*\}$$
   has size $|B_{q,e}| = q + q/p^e + 1$ and produces the strictly non-canonical $q$-divisible dual multiset $\mathcal{M}_{q,e} = \sum_{b \in B_{q,e}} \chi_{b^\perp} - \chi_{\mathrm{PG}(2,q)}$ of cardinality $(q/p^e)(q+1) + q$, with $\max_P \mathcal{M}_{q,e}(P) = q/p^e < q$, zero full lines, and $c_0 + c_1 = q/p^e + 1 \le q - 1$ universally (including $p = 2, 3$: e.g., $n = 14 = 2 \cdot 5 + 4$ over $\mathbb{F}_4$, $n = 39 = 3 \cdot 10 + 9$ over $\mathbb{F}_9$, $n = 44 = 4 \cdot 9 + 8$ over $\mathbb{F}_8$). Cone-lifting lifts $\mathcal{M}_{q,e}$ to non-canonical $q^r$-divisible multisets of cardinality $(q/p^e) s_i + s_{i+1}$ for all $r \ge 1$ and $0 \le i < r$.

2. **Exact Planar Non-Canonical Threshold Theorem ($r = 1, c_1 = 1$):**
   Extending Kurz's Appendix `app_p5` duality argument to arbitrary prime powers $q$, a $q$-divisible multiset in $\mathrm{PG}(2, q)$ of size $c(q+1)+q$ ($0 \le c \le q-1$) is non-canonical iff $\mathrm{PG}(2, q)$ admits a non-trivial blocking set of size $\le c + q + 1$. Hence the exact planar threshold is
   $$c_{\mathrm{plane}}^*(q) = b_{\min}(q) - (q + 1),$$
   yielding:
   - **All square prime powers $q = q_0^2$:** $c_{\mathrm{plane}}^*(q_0^2) = \sqrt{q} = q_0$ (exact by Bruen 1970, uniquely attained by $q_0 \chi_{\mathrm{PG}(2, q_0)^*}$).
   - **Prime cubes $q = p^3$:** $c_{\mathrm{plane}}^*(p^3) = p^2 = q^{2/3}$ (exact by Blokhuis–Storme–Szőnyi 1999).
   - **General $q = p^f$ ($f \ge 2$, smallest prime factor $\ell(f) \mid f$):** $c_{\mathrm{plane}}^*(q) \le q^{1 - 1/\ell(f)}$.
   Both $\sqrt{q}$ and $q^{2/3}$ strictly beat Kurz's prime-field projective-triangle threshold $(q+1)/2$ for every $q_0 \ge 2$.

3. **Fractional-Divisibility `(1, 1)`-Collapse ($\Delta = p^{af - b}$, $b > 0$):**
   Every line of $\mathrm{PG}(2, q)$ meets $B_{q,e}$ in $\equiv 1 \pmod{p^e}$ points, so:
   - The **primal** blocking set $B_{q,e}$ is itself projective ($0/1$-valued), $p^e$-divisible ($b = f - e$), with zero full lines and $S_q(1, f-e)$-adic expansion $1 \cdot (q+1) + (q/p^{2e}) \cdot p^e$. In particular, for **every** square field $q = q_0^2$ and $\Delta = q_0$, the Baer subplane $\mathrm{PG}(2, q_0)$ breaks canonicity at the **minimum possible mixed digits $(c_0, c_1) = (1, 1)$** (ruling out any nontrivial additive digit-sum threshold $c_0 + c_1 \le K$ with $K \ge 2$ for all $q_0 \ge 3$, e.g., $n = 13 = 1 \cdot 10 + 1 \cdot 3$ for $\Delta = 3$ over $\mathbb{F}_9$).
   - The **rescaled dual** $\mathcal{N}_{q,e} = \frac{1}{p^e} \mathcal{M}_{q,e}$ is an exact integer $(q/p^e)$-divisible ($b = e$) multiset of cardinality $(q/p^{2e})(q+1) + (q/p^e)$, strictly non-canonical with $\max_P \mathcal{N}_{q,e}(P) = q/p^{2e} < q/p^e$ and zero full lines whenever $f/e \ge 3$ (e.g., $n = 22 = 2 \cdot 9 + 4$ for $\Delta = 4$ over $\mathbb{F}_8$, $n = 93 = 3 \cdot 28 + 9$ for $\Delta = 9$ over $\mathbb{F}_{27}$).

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_kurz_nonprime_digit_rule_and_baer.py` (`python -W error`, AST audit `0/0/0`, runtime `0.52s`, `SHA256-16: 64962c589a87d733`, `OVERALL: ALL PASS`). Explicitly constructs $\mathrm{PG}(2, q)$ and verifies primal $B_{q,e}$, dual $\mathcal{M}_{q,e}$, and rescaled dual $\mathcal{N}_{q,e}$ across 7 exact `(q, e)` pairs ($\mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_9, \mathbb{F}_{16}\ (e=1,2), \mathbb{F}_{25}, \mathbb{F}_{27}$), plus cone lifting across 12 field-subfield pairs and levels $r = 1 \dots 5$.
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/KurzNonPrimeDigitRule.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), proving all universal algebraic identities (`trace_redei_dual_cardinality`, `trace_redei_dual_q_divisibility`, `nonprime_digit_rule_violation`, `baer_and_cube_beat_projective_triangle`, `square_field_baer_fractional_collapse_11`, `cone_lift_mod_q2_identity`, `cone_lift_exact_cardinality`) plus an **axiom-free** finite-plane certificate `pg24_baer_primal_and_dual_verified` on all 21 points and 21 lines of $\mathrm{PG}(2, 4)$.

## 3. Honest Scope & Limitations

- The exact planar sharpness statements $c_{\mathrm{plane}}^*(q_0^2) = q_0$ and $c_{\mathrm{plane}}^*(p^3) = p^2$ apply to planar examples in $\mathrm{PG}(2, q)$ at $(r=1, c_1=1)$ and invoke the classical blocking-set lower bounds of Bruen (1970) and Blokhuis–Storme–Szőnyi (1999) for the lower-bound direction; our Lean 4 kernel formalizes the constructive algebraic upper bounds, cone-lifting arithmetic, and the concrete axiom-free $\mathrm{PG}(2, 4)$ plane certificate.
- Higher-dimensional ($v \ge 4$) non-canonical examples below the planar threshold $c_{\mathrm{plane}}^*(q)$ and complete sufficient conditions for non-prime fields remain open.
