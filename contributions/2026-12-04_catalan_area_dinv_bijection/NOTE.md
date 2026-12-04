# Explicit Area–Dinv Bijection for the $(q,t)$-Catalan Polynomial (`arXiv:2612.06069`)

**Source:** Jineon Baek, Byung-Hak Hwang, Joonhyun La & Hongseok Yang, *An area--dinv bijection for the $(q,t)$-Catalan polynomial*, `arXiv:2612.06069` (`math.CO`).

## Summary of Exact Signed-Correspondence Certification & Constructive Lean 4 Formalization

We independently verify the signed-correspondence machinery, Garsia–Milne involution principle construction, and every single worked example of `arXiv:2612.06069` using a pure-stdlib zero-float exact Python verifier ([verify_catalan_area_dinv_bijection.py](src/verify_catalan_area_dinv_bijection.py)) and a 20-theorem zero-dependency constructive Lean 4.36.0 proof ([CatalanAreaDinvBijection.lean](lean/CatalanAreaDinvBijection.lean), `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

1. **Monomial Order, Oriented Factor Lists, Units, Finite Quotients & Product Rule (`T1`–`T6`):**
   - Certifies the injective order homomorphism $g(q^a t^b x^c) = (c, a + b, b) \in \mathbb{Z}^3$, strict trichotomy, transitivity, multiplicative compatibility, $t \succ q \succ 1$, and $x q^a t^b \succ 1$ (`T1`–`T3`).
   - Proves constructively that BOTH positive- and negative-orientation elementary unit correspondences $(1 - u)(1 - u)^{-1} \rightleftarrows \{\varnothing\}$ (`T4`–`T5`) and the finite-quotient correspondence $1 - u^d \rightleftarrows (1 - u)(1 + u + \dots + u^{d-1})$ for all $d \ge 1$ (`T6`) are exact weight-preserving fixed-point-free involutions.
   - Verifies the greedy ordered **Product Rule** (`def:productrule` / `lem:productrule`) exhaustively on repeated-monomial oriented factor lists.
2. **Signed-Correspondence Engines, Composition & Remark 7.3 Involution $I_n$ (`T7`–`T14`):**
   - Proves universally in Lean 4 (`T7`) that **Remark 7.3** converts any $(\area, \dinv)$-exchanging bijection $(\Omega_n, \Omega_n')$ into an exact involution $I_n$ exchanging $\area$ and $\dinv$ with fixed-point set $\{x \mid \area(x) = \dinv(x)\}$, alongside the Garsia–Milne odd-length sign-parity termination law (`T8`).
   - Exhaustively certifies `lem:reduce` (unreduced $\rightleftarrows$ reduced labels) across ALL `18` partitions of size $m = 1 \dots 5$, BOTH `lem:roundtrip` (a) basis direction and (b) polynomial direction on all $3^k$ labels (`k = 1..5` in Python; axiom-free kernel `k = 1..4` in Lean `T9`–`T10`), signed-correspondence composition (`lem:compose`), exact partial-fraction identity (`lem:pole`, `j = 1..3`), and hook transposition symmetry $\tau : \cW_m(q,t;x) \to \cW_m(t,q;x)$ (`lem:transpose`, `T14`).
3. **Complete Audit of All 5 Worked Examples in Section 8 & Corollary 7.4 Zero Valleys (`T15`–`T20`):**
   - **Example 8.1:** Certifies all `5` Dyck paths of $\Omega_3$ (`3` orbits), all `14` Dyck paths of $\Omega_4$ (`8` orbits), $\Omega_5$'s non-involution `4`-cycle $01011 \mapsto 01220 \mapsto 01200 \mapsto 01112 \mapsto 01011$ (`(3,5) <-> (5,3)`), the `(4,4)` swap $01120 \leftrightarrow 01201$, and exact orbit counts across all `42` paths (`2 + 2\cdot 18 + 4 = 42` for $\Omega_5$ vs `4 + 2\cdot 19 = 42` for $I_5$).
   - **Examples 8.2, 8.3 & 8.4:** Independently evaluates ALL `11/11` printed hook labels (moves `0, 1, 2` on `(2,1)` at $n=3$; moves `0, 1, 2, 3, 4, 58` on `(3,3,1)` and `(4,2,1)` at $n=7$; first & last labels on `(4,3,1)` at $n=8$), certifying every single sign, monomial weight (`q t^2`, `q^6 t^7`, `q^7 t^{10}`), transpose invariance, and height datum (`T17`–`T19`).
   - **Example 8.5 & Corollary 7.4:** Certifies counter-augmented path labels `(0012; k_{0,1}=k_{2,0}=1)` $\leftrightarrow$ `(0001; k_{0,2}=k_{1,0}=1)` and their zero-valley images `(001220, {5,6})` $\leftrightarrow$ `(001100, {4,6})` exchanging `(5, 2)` $\leftrightarrow$ `(2, 5)` while changing the non-zero-valley `0`-count from `2` to `3` (`T20`).

## Artifacts

- Python verifier: `src/verify_catalan_area_dinv_bijection.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `d1209cd53f6912d6de3bbaade367bd251739f772d0d1680db499dbee98d4678b`)
- Deterministic certificate: `certificates/catalan_area_dinv_bijection_cert.json`
- Lean 4.36.0 proof: `lean/CatalanAreaDinvBijection.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)
