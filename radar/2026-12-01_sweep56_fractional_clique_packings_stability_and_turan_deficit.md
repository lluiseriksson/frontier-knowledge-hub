# Sweep #56 Radar — Sharp Fractional Clique Packings: Stability, Universal Johnson-Scheme Inversion, Finite-Turán Deficit, & Multi-Scale Chord Barriers (`arXiv:2611.41062v1`)

- **Date:** `2026-12-01`
- **Target:** Jialin He & Fuhong Ma, *Sharp fractional clique packings in clique-free graphs*, [`arXiv:2611.41062v1`](https://arxiv.org/abs/2611.41062) (submitted 2026-11-30).
- **Contribution Package:** [`contributions/2026-12-01_fractional-clique-packings-stability-johnson-inverse-and-turan-deficit/`](../contributions/2026-12-01_fractional-clique-packings-stability-johnson-inverse-and-turan-deficit/NOTE.md) (`Contribution #65`, `OPP-2026-12-01-73`).

## 1. Signal & Audit Summary

He and Ma determine the exact optimal uniform linear coefficient $\gamma_{r,M} = \min\{1, \frac{2(M-1)}{r(M-r+1)}\}$ in $\nu_r^*(G) \ge \gamma_{r,M}(e(G) - \rho_{r-1} n^2)$ for $K_{M+1}$-free graphs via fractional symmetrization, PSD Gram reductions, and Tinarrage's sharp approximate Carathéodory theorem (`arXiv:2606.25854v1`), and lift it to asymptotic integer $K_r$-packings for $H$-free graphs.

Their Section 4 (*Concluding remarks*) explicitly leaves open:
1. Classification of all equality cases and stability theorems (L726–728);
2. Finite corrections when replacing $\rho_{r-1} n^2$ by $t_{r-1}(n)$ (L718–724, giving $K_5$ counterexamples for $r = 3, 4$);
3. Fixed-density packing curves for $M \ge r + 2$ (L703–716).

## 2. Verified Frontier Deliverables (Contribution #65)

1. **Complete equality locus & exact $L^2$ stability ($M = r$) + 2D extremal simplex ($M = r + 1$):**
   - Exact global identity for $M = r$: $\nu_r^*(K_a) - (e(K_a) - \rho_{r-1}) = \frac{1}{2}[\sum_{i=1}^{r-2}(a_i - \frac{1}{r-1})^2 + (a_{r-1}+a_r - \frac{1}{r-1})^2]$, giving a complete 1D equality continuum.
   - Complete 2D extremal simplex $a_1 = \dots = a_{r-2} = \frac{1}{r-1}$, $a_{r-1}+a_r+a_{r+1} = \frac{1}{r-1}$ for $M = r + 1$, certified by both a 3-clique primal packing and a triangle dual cover (coexisting with the balanced Turán point $T_{r+1}$).
2. **Universal Johnson-scheme fractional $K_r$-decomposition & exact local $L^2$ stability ($M \ge r + 2$):**
   - Closed-form inverse $x_I = \binom{M-4}{r-2}^{-1}(W(I) - \frac{r-2}{M-3} D(I) + \frac{(r-2)(r-1)}{(M-2)(M-3)} W_{\mathrm{tot}})$ saturating every edge identically.
   - Universal strict positivity proof on the explicit $\ell_\infty$ ball $\|\delta\|_\infty \le \frac{M-r}{2 r M (M-2)}$ for ALL $r \ge 3, M \ge r + 2$, yielding the exact local quadratic gap $\nu_r^* - \gamma_{r,M}(e - \rho_{r-1}) = \frac{(r-2) M}{r(r-1)(M-r+1)} \sum \delta_i^2$.
   - Bimodal global barrier near $T_{r-1}$ showing raw additive gap $\to 0$ at bounded $L^2$ distance $\sqrt{\frac{M-r+1}{M(r-1)}}$ from $T_M$.
3. **Exact universal finite-Turán deficit law:**
   - $\nu_r^*(G) \ge \gamma_{r,M}(e(G) - t_{r-1}(n)) - \gamma_{r,M}\frac{q(r-1-q)}{2(r-1)}$ ($q = n \bmod (r-1)$), attained with zero gap by $T_M(n)$ whenever $M \mid n$, unifying both of He–Ma's $K_5$ counterexamples ($r = 4 \to \frac{1}{3}$, $r = 3 \to \frac{2}{9}$).
4. **Full support rigidity ($N = M$) & multi-scale $K_s$-chord dominance barrier:**
   - Exact Gram support-drop gain $\frac{(r-2)(M-N)}{(N-1)(M-r+1)} > 0$ for $r \le N < M$ forces $N = M$ at every positive-excess equality case for $M \ge r + 2$.
   - All lifted $K_s$-packing chords $\ell_s(d)$ ($r \le s \le M - 1$) meet at $(\rho_M, \frac{\rho_M}{\binom{r}{2}})$ with strictly increasing slopes $\mu_s$, proving $\ell_r(d) > \ell_s(d)$ on $[\rho_{r-1}, \rho_M)$.

## 3. Verification Status

- `verify_fractional_clique_packings.py`: `AST_AUDIT: 0/0/0 PASS`, 6,915 exact checks, `SHA256-16: 016b3820a2074acf`, `OVERALL: ALL PASS`.
- `FractionalCliquePackings.lean`: `lean -DwarningAsError=true` `EXIT=0` (`4.80s`), 9/9 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.

## 4. Open Frontier Hook

Determine whether $T_M$ is the unique positive-excess full-support ($N = M$) equality case for $M \ge r + 2$ globally on the simplex (outside the explicit Johnson-scheme saturation ball $\|\delta\|_\infty \le \frac{M-r}{2 r M (M-2)}$) by classifying equality in Tinarrage's approximate Carathéodory theorem (`Lemma 2.1` / `Lemma 2.3` of He–Ma).
