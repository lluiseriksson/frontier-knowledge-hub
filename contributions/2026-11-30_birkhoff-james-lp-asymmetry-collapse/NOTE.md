# Universal Dimension & Complex-Scalar Collapse for the Birkhoff–James Asymmetry Constant $R(L^p(\mu)) = R(\ell^p(2))$, Exact Algebraic Closed Forms for $p \in \{3/2, 3, 4/3, 4\}$, Single-Line Complex SOS for $L^4$, and Exact Catenary $p \to 2$ Law

- **Contribution ID:** `OPP-2026-11-30-22` (Contribution #16, MSI `knowledge-scout` handoff Cycle #2)
- **Target Paper:** Janko Bračič & Cristina Diogo, *"Characterisations of symmetric Birkhoff--James orthogonality via numerical ranges"*, `arXiv:2611.34716v1` (Nov 2026), Section 4 (Proposition 4.11 & Corollary 4.12)
- **Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)
- **Licenses:** `MIT` (code & Lean), `CC-BY-4.0` (mathematical note)
- **Linked `lluiseriksson` Repos:** `functional-numradius-mercer-banach-lp` (`ARR-2026-5M3WZ4JKQK87RAWC`), `complex-polynomial-szego-mahler-geometry`, `harmonic-uncertainty-legendre-toeplitz`
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Q}(\sqrt{3}) / \mathbb{Q}(\sqrt{7})$ verifier (`src/verify_bj_lp_asymmetry.py`, ALL PASS) + zero-dependency Lean 4.36.0 (`lean/BirkhoffJamesLpAsymmetry.lean`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

---

## Summary of Main Results

In `arXiv:2611.34716v1`, Bračič & Diogo introduce the Birkhoff–James asymmetry constant $R(\mathscr{X}) = \sup_{(x,\xi)\in\Pi_{\mathscr{X}}}\|I - x\otimes\xi\| \in [1, 2]$, prove that $s_W(\mathscr{X}) = R(\mathscr{X})^{-1}$ is the exact maximal radius around $I$ on which the simultaneous zero inclusion (`S0I`) property holds locally, derive a 1D variational formula for $n = 2$ (Prop. 4.11), and record only the lower bound $R(\ell^p(n)) \ge R(\ell^p(2))$ for $n \ge 3$.

We establish three sharp upgrades:

### Theorem 1 — Universal Dimension & Complex-Scalar Collapse ($R(L^p_{\mathbb{C}}(\mu)) = R(\ell^p_{\mathbb{R}}(2))$ for ALL $p, \mu$)

For **every** $p \in [1, \infty]$ and **every** real or complex $L^p(\mu)$ space with $\dim L^p(\mu) \ge 2$ (including $\ell^p_{\mathbb{C}}(n)$, $\ell^p_{\mathbb{R}}(n)$ for all $n \ge 2$, $\ell^p$, and $L^p([0,1])$):
$$R\big(L^p_{\mathbb{C}}(\mu)\big) = R\big(L^p_{\mathbb{R}}(\mu)\big) = R\big(\ell^p(n)\big) = R\big(\ell^p(2)\big) = \max_{0\le\tau\le 1}\big(\tau^{p-1}+(1-\tau)^{p-1}\big)^{1/p}\big(\tau^{q-1}+(1-\tau)^{q-1}\big)^{1/q}.$$

**Proof (6 lines):**
1. Cases $p \in \{1, 2, \infty\}$ give $R = 2, 1, 2$. By reflexive duality $R(L^p(\mu)) = R(L^q(\mu))$ (Cor. 4.9(ii) of `2611.34716`), assume $2 < p < \infty$.
2. For any unit $x \in S_{L^p(\mu)}$ with supporting functional $\xi = \operatorname{sgn}(x)|x|^{p-1}$ and any $y \in L^p(\mu)$ with $\langle y, \xi\rangle = s \ne 0$, define the probability measure $d\nu = |x|^p d\mu$ on $\{x \ne 0\}$ and $T = y/(sx) \in L^p(\nu)$, so $\mathbb{E}_\nu[T] = 1$. Since $C := R(\ell^p(2))^p > 1$, mass of $y$ on $\{x = 0\}$ only decreases $\|y - sx\|_p^p / \|y\|_p^p$, so it suffices to show $\mathbb{E}_\nu[|T - 1|^p - C|T|^p] \le 0$.
3. On $\mathbb{R}$, $f(u) := |u - 1|^p - C|u|^p$ satisfies $\sup_{\mathbb{E}[U]=1}\mathbb{E}[f(U)] = 0$ (by Carathéodory on 2-point measures, i.e. $\ell^p_{\mathbb{R}}(2)$), hence admits a supporting tangent line $f(u) \le b^*(u - 1)$ for all $u \in \mathbb{R}$.
4. For complex $T = U + i V$, set $s = V^2 \ge 0$, $h_p(u, s) := ((u-1)^2 + s)^{p/2} - C(u^2 + s)^{p/2}$, and $\gamma := C^{2/(p-2)} > 1$. Where $(u - 1)^2 \le \gamma u^2$, $\partial_s h_p \le 0$ for all $s \ge 0$, so $h_p(u, s) \le f(u) \le b^*(u - 1)$.
5. On the closed interval $\overline{I_\gamma} = \{u : (u-1)^2 \ge \gamma u^2\}$, $1 - 2u > 0$, and $\partial_s h_p = 0$ uniquely at $s_*(u) = \frac{(u-1)^2 - \gamma u^2}{\gamma - 1} \ge 0$, where $u^2 + s_*(u) = \frac{1 - 2u}{\gamma - 1}$ and $(u-1)^2 + s_*(u) = \frac{\gamma(1 - 2u)}{\gamma - 1}$, yielding
   $$h_p(u, s) \le h_p(u, s_*(u)) = \frac{C}{(\gamma - 1)^{p/2 - 1}}(1 - 2u)^{p/2}.$$
6. Because $p/2 > 1$, $u \mapsto h_p(u, s_*(u)) - b^*(u - 1)$ is **convex** on $\overline{I_\gamma}$, so it attains its maximum at an endpoint $u_\pm \in \partial I_\gamma$ where $s_*(u_\pm) = 0$, giving $h_p(u_\pm, 0) - b^*(u_\pm - 1) = f(u_\pm) - b^*(u_\pm - 1) \le 0$. Taking $\mathbb{E}_\nu[\cdot]$ completes the proof. $\square$

---

### Theorem 2 — Exact Algebraic Closed Forms & Single-Line Complex SOS for $p \in \{3/2, 3, 4/3, 4\}$

1. **Exact $L^4$ / $L^{4/3}$ Closed Form & Single-Line Complex SOS Identity:**
   With $a = \tau^{1/3}$, $b = (1-\tau)^{1/3}$ ($a^3+b^3=1$) and $y = (a+b)^3 \ge 1$, $F(4, \tau)^4 = y - (y-1)^3/9$, whose exact cubic factorization
   $$\left(1 + \frac{2}{\sqrt{3}}\right) - \left(y - \frac{(y-1)^3}{9}\right) = \frac{1}{9}\big(y - 1 - \sqrt{3}\big)^2\big(y - 1 + 2\sqrt{3}\big) \ge 0$$
   proves
   $$R\big(L^4_{\mathbb{C}}(\mu)\big) = R\big(L^{4/3}_{\mathbb{C}}(\mu)\big) = \left(1 + \frac{2}{\sqrt{3}}\right)^{\!1/4} \approx 1.21156503, \qquad s_W\big(L^4(\mu)\big) = \big(2\sqrt{3} - 3\big)^{1/4} \approx 0.82537873.$$
   Moreover, for **every** $z \in \mathbb{C}$, the exact polynomial SOS identity holds directly in $\mathbb{Q}(\sqrt{3})[\operatorname{Re} z, \operatorname{Im} z]$:
   $$|z - 1|^4 - \left(1 + \frac{2}{\sqrt{3}}\right)|z|^4 + \big(10 + 6\sqrt{3}\big)(\operatorname{Re} z - 1) = -\frac{2}{\sqrt{3}}\left[\left(|z|^2 + \sqrt{3}\operatorname{Re} z - \frac{3 + 3\sqrt{3}}{2}\right)^{\!2} + \big(3 + 2\sqrt{3}\big)(\operatorname{Im} z)^2\right] \le 0.$$

2. **Exact $L^3$ / $L^{3/2}$ Closed Form:**
   With $w = \sqrt{\tau(1-\tau)} \in [0, 1/2]$, $F(3, \tau)^3 = (1 - 2w^2)(1 + 2w)$, whose exact cubic factorization
   $$27\left(\frac{17 + 7\sqrt{7}}{27} - (1 - 2w^2)(1 + 2w)\right) = \big(6w + 1 - \sqrt{7}\big)^2\left(3w + \frac{1}{2} + \sqrt{7}\right) \ge 0$$
   (attained uniquely at $w_* = (\sqrt{7}-1)/6$) proves
   $$R\big(L^3_{\mathbb{C}}(\mu)\big) = R\big(L^{3/2}_{\mathbb{C}}(\mu)\big) = \left(\frac{17 + 7\sqrt{7}}{27}\right)^{\!1/3} \approx 1.09573143, \qquad s_W\big(L^3(\mu)\big) = \left(\frac{7\sqrt{7} - 17}{2}\right)^{\!1/3} \approx 0.91263240.$$

---

### Theorem 3 — Exact Catenary Second-Order Law as $p \to 2$

Because $\frac{p-2}{p} + \frac{q-2}{q} = 0$ identically for all conjugate exponents $1/p + 1/q = 1$, both the first-order and second-order binary-entropy terms cancel identically in $\ln F(2 + \varepsilon, \tau)$, leaving
$$\lim_{p \to 2} \frac{R\big(L^p(\mu)\big) - 1}{(p - 2)^2} = \frac{1}{2} \max_{0 < \tau < 1} \tau(1-\tau)\left(\ln\frac{1-\tau}{\tau}\right)^2 = \frac{x_*^2 - 1}{2} \approx 0.21961442,$$
where $x_* \approx 1.19967864$ is the unique positive root of the catenary / Laplace-limit equation $x_* \tanh x_* = 1$ (and $\tau_* \to \frac{1 - 1/x_*}{2} \approx 0.08322172$).
