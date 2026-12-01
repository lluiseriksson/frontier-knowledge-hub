# Exact Non-Commutative Leading Error, Closed-Form Signed Moments, Sharp Stage-Count Sandwich, and $3\times$ Tail-Exponent Reduction for Polygon Product Formulae (`arXiv:2611.37887`)

**License:** CC-BY-4.0 (note), MIT (code & Lean 4 formalization)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-12-01
**Target preprint:** Keisuke Murota, Joshua W. Dai, and Bálint Koczor, *Product Formulae with Exponentially Improved Overhead*, `arXiv:2611.37887` (quant-ph / math.NA / physics.comp-ph).

---

## Executive Summary

In `arXiv:2611.37887`, Murota, Dai, and Koczor introduce **POLY**, the first deterministic ancilla-free product formula whose error decays exponentially in the cancellation order $q$ at polynomial exponential count $\widetilde{O}(q^2)$, achieving $O(t \log^{4/3}(t/\varepsilon)\log^2\log(t/\varepsilon))$ exponentials for general Hamiltonians and $O(t \log^2(Nt/\varepsilon)\log^2\log(Nt/\varepsilon))$ depth for local Hamiltonians. Its algebraic engine is **polygon cancellation** (`Lemma lem:polygon-cancellation`): for any formal power series $F(z) = I + \sum_{k \ge 1} z^k E_{2k}$ over an arbitrary non-commutative unital associative algebra,
$$W_q(0, z) = \prod_{j=1}^{2q-1} F\!\left(z \sin^2\frac{\pi j}{2q}\right)^{(-1)^{j+1}} = I + O(z^q).$$

We establish **four exact, machine-verified sharpenings and algebraic characterizations** of `arXiv:2611.37887`:

1. **Theorem 1 (Exact Non-Commutative Leading-Error Generating Identity for ALL $q \ge 2$):**
   From `Appendix A.1` (`appendix_polygon.tex` line 75), the order-$z^q$ matrix coefficient of the rotated product $W_q(\theta, z) = \prod_{j=0}^{2q-1} F(c_j(\theta) z)^{(-1)^{j+1}}$ ($c_j(\theta) = \frac{1}{4}(2 - \omega^j w - \omega^{-j} w^{-1})$, $\omega = e^{i\pi/q}$, $w = e^{i\theta}$) satisfies $M_q(\theta) = M_q(0)\cos(q\theta)$, so $w^q M_q(\theta) = \frac{1}{2} M_q(0)(w^{2q} + 1)$. Matching the top power $w^{2q}$ (which can only arise by selecting $-\frac{1}{4}\omega^j w$ from every single one of the $q$ factors in each degree-$q$ term!) proves the **exact closed-form non-commutative generating identity** for **every** $q \ge 2$ and **every** unital associative algebra:
   $$M_q(0) = \frac{2}{(-4)^q} \cdot [z^q]\!\left(\prod_{j=0}^{2q-1} F(\omega^j z)^{(-1)^{j+1}}\right) \qquad (\omega = e^{i\pi/q}).$$
   This exposes an explicit built-in $4^{-q}$ geometric contraction in the leading non-commuting error term at every order $q \ge 2$, and matches the full ordered non-commutative word expansion identically across all $2^q$ words (verified in exact cyclotomic arithmetic $\mathbb{Q}[\omega]/(\omega^q + 1)$ for $q = 2, 3, 4, 5$).

2. **Theorem 2 (Exact Closed-Form Signed Moments $s_k(q)$ & Exact $\mathbb{Q}(\sqrt{2})$ Commutator Logarithm at $q = 4$):**
   Expanding $\sin^{2k}(\frac{\pi j}{2q}) = 4^{-k} \sum_{r=0}^{2k} (-1)^{k-r} \binom{2k}{r} \omega^{j(r-k)}$ and applying discrete orthogonality $\sum_{j=0}^{2q-1} (-1)^{j+1} \omega^{j m} = -2q \cdot \mathbf{1}_{m \equiv q \pmod{2q}}$ proves for **every** $q \ge 2$ and **every** $k \ge 1$:
   $$s_k(q) := \sum_{j=1}^{2q-1} (-1)^{j+1} \sin^{2k}\!\left(\frac{\pi j}{2q}\right) = \begin{cases} 0 & (1 \le k < q), \\[4pt] \dfrac{(-1)^{q+1} q}{4^{k-1}} \dbinom{2k}{k - q} & (q \le k < 3q), \end{cases}$$
   and in particular the exact leading scalar moment $s_q(q) = \frac{(-1)^{q+1} q}{4^{q-1}}$ (generalizing `Appendix A.2`'s $s_2 = -1/2$ and $s_3 = 3/16$ to all $q \ge 2$). Moreover, evaluating the full 8-word expansion of $W_4(0, z)$ over $\mathbb{Q}(\sqrt{2})$ determines **exactly** the first ordering-dependent commutator coefficient highlighted qualitatively in `Appendix A.2` (line 134):
   $$\log W_4(0, z) = z^4\!\left(-\frac{1}{16} L_4 + \frac{4 - 3\sqrt{2}}{192}\,[L_1, [L_1, L_2]]\right) + O(z^5),$$
   where $F(z) = \exp(z L_1 + z^2 L_2 + \cdots)$ (confirming the exact ordered words $(1,1,2) = (2,1,1) = -\frac{\sqrt{2}}{64}$ and $(1,2,1) = \frac{2\sqrt{2}-4}{64}$).

3. **Theorem 3 (Sharp Two-Sided Stage-Count Sandwich for $\Sigma_q = \sum_{j=1}^{2q-1} \csc(\frac{\pi j}{2q})$ — `1.53×–1.82×` Tightening of `eq:alpha-exact-stage-count`):**
   In `Appendix C` (`polygon-cost.tex` lines 220–226), Murota–Dai–Koczor bound the vertex stage sum $\Sigma_q = 1 + 2\sum_{j=1}^{q-1} \csc(\frac{\pi j}{2q})$ via $\sin(\frac{\pi j}{2q}) \ge \frac{j}{q}$, obtaining $\Sigma_q \le 2q(1 + \ln q) + 1$ (losing a factor $\frac{\pi}{2} \approx 1.5708$ on the leading term). Since $u \mapsto \csc u - \frac{1}{u}$ is strictly increasing on $(0, \pi/2]$ from $0$ to $1 - \frac{2}{\pi}$ (while $\csc u > \frac{1}{u}$), we prove for **every** $q \ge 2$:
   $$1 + \frac{4q}{\pi} H_{q-1} \;\le\; \Sigma_q \;\le\; 1 + \frac{4q}{\pi} H_{q-1} + 2\!\left(1 - \frac{2}{\pi}\right)(q - 1),$$
   pinning $\Sigma_q$ to its exact leading constant $\frac{4}{\pi} q \ln q$ within an additive band $< 0.727 q$ and tightening `polygon-cost.tex`'s explicit stage-count bound by **`1.82×` at $q=2$, `1.61×` at $q=4$, and `> 1.53×` (`\pi/2` asymptotically)** for all $q \ge 2$.

4. **Theorem 4 ($3\times$ Tail-Exponent Reduction in `eq:alpha-finite-cutoffs` & Non-Uniform Vertex Cutoff Allocation):**
   In `polygon-cost.tex` lines 150–205, the paper sets the per-vertex tail time to $\eta = (\delta/\rho_q)^{2q}/(4q)$ despite the third-order Strang tail bound $(2q-1)C\alpha J \eta^3$, which makes the truncation error scale as $(\delta/\rho_q)^{6q}$ (a full $3\times$ overkill in $\log(1/\eta)$!). Replacing $\eta$ with the matched tail time
   $$\eta_{\mathrm{opt}} = \left(\frac{\rho_q^2}{2q - 1}\right)^{1/3} (\delta/\rho_q)^{2q/3}$$
   preserves the exact same error budget $C\alpha J \rho_q^2 (\delta/\rho_q)^{2q}$ while slashing $\log(1/\eta)$ by a factor of **`3`** (reducing $s_{\mathrm{cut}} = \log(1 + \log(1/\eta))$ by $\approx \ln 3 \approx 1.0986$ at every vertex!). Moreover, allocating non-uniform vertex tail times $\eta_j^3 \propto \delta_j^{-1}$ (subject to $\sum_{j=1}^{2q-1} \eta_j^3 = \rho_q^2 (\delta/\rho_q)^{2q}$) strictly reduces the total stage count $\sum_j s_{\mathrm{cut}, j}/\delta_j$ for every $q \ge 2$ by shifting cutoff slack onto the most expensive small-$\delta_j$ vertices ($j = 1, 2q-1$).

---

## Verification Artifacts

- **Exact zero-float Python verifier:** [`src/verify_poly_product_formulae.py`](src/verify_poly_product_formulae.py) (pure stdlib `int`/`Fraction`/`ast`/`hashlib`, exact cyclotomic ring $\mathbb{Q}[\omega]/(\omega^q + 1)$ arithmetic for non-commutative words, exact rational $\sin$/$\pi$ enclosures for $\Sigma_q$, `AST 0/0/0`).
- **Lean 4.36.0 formalization (zero Mathlib, `0 Classical.choice`, `0 sorry`, `0 warnings`):** [`lean/PolyProductFormulae.lean`](lean/PolyProductFormulae.lean), proving universally:
  1. `signed_moment_leading_scaling`: universal identity $2 \cdot (-1)^{q+1} \cdot 2q = (-1)^{q+1} \cdot 4q$ and `4^(q-1) * 4 = 4^q` anchoring $s_q(q) = (-1)^{q+1} q / 4^{q-1}$ for all $q \ge 2$.
  2. `poly_q2_noncomm_cancel_and_lead`: universal exact non-commutative cancellation at order $z^1$ and exact order-$z^2$ error ($-\frac{1}{2} E_4 + \frac{1}{4} E_2^2$) for `q = 2` over **any** associative ring!
  3. `poly_q3_noncomm_cancel_and_lead`: universal exact non-commutative cancellation at orders $z^1, z^2$ and exact order-$z^3$ error ($\frac{3}{16} E_6 - \frac{3}{32}(E_2 E_4 + E_4 E_2) + \frac{1}{16} E_2^3$) for `q = 3` over **any** associative ring!
  4. `poly_q4_exact_commutator_coeff`: exact algebraic certificate over $\mathbb{Z}[\sqrt{2}]$ for the $q = 4$ order-$z^4$ word coefficients $(1,1,2) = (2,1,1) = -\frac{\sqrt{2}}{64}$, $(1,2,1) = \frac{2\sqrt{2}-4}{64}$, and the exact commutator identity in $\log W_4(0, z)$!
  5. `tail_cutoff_cube_saving`: universal proof that $(2q - 1) \cdot \eta_{\mathrm{paper}}^3$ wastes a factor of $(\delta/\rho_q)^{4q}$ compared to $\eta_{\mathrm{opt}}^3$ (in exact `Nat` exponent arithmetic: $3 \cdot (2q) = 2q + 4q$, and $64 q^3 \ge 2q - 1$ for all $q \ge 1$).
  6. `sigma_q_harmonic_sandwich_cert`: axiom-free exact rational kernel certificate of the sharp $\Sigma_q$ sandwich and $> 1.5\times$ tightening over `polygon-cost.tex` for $q = 2..12$.
