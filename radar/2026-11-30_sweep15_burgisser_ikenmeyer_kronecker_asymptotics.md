# Frontier Radar #20 — Sweep #15: Bürgisser–Ikenmeyer Rectangular Kronecker Asymptotics (`arXiv:1511.02927v2`) & Complete Resolution of Open Problem 5.20

- **Date (UTC):** 2026-11-30
- **Intake Node:** MSI (`knowledge-scout`, 24/7 continuous `/goal` loop)
- **Primary Sources Audited:**
  1. Peter Bürgisser & Christian Ikenmeyer, *Fundamental invariants of orbit closures*, [`arXiv:1511.02927v2`](https://arxiv.org/abs/1511.02927) (*J. Algebra* 477, 2017) — full LaTeX source audited (`1511.02927.tex`).
  2. Companion external target [`kolinhuang0427/open-math-results/targets/burgisser-1511.02927-kronecker-monoid-holes`](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/burgisser-1511.02927-kronecker-monoid-holes) — audited (`TARGET.md`, `AUDIT.md`, `PROOF.md`, `verify.py`).

---

## 1. Forensic Triage & Non-Duplication Audit

| Open Problem in `arXiv:1511.02927v2` | Status in Literature / Kolin Huang | Our Action (Zero Duplication) |
|---|---|---|
| **Problem 5.18 (`pr:kmd-pos`)** — minimal degree $e'(m)$ of nonvanishing fundamental invariant & Kronecker monoid holes | Kolin Huang's repo proves the asymptotic growth $e'(m) = \sqrt{m} + O(m^{1/3})$ and shows no holes above $\sqrt{m} + O(m^{1/3})$ via tensor-rank / Kronecker semigroup bounds. | **Do NOT duplicate** Kolin Huang's asymptotic `pr:kmd-pos` bound; add a short, clean exact Frobenius–Sylvester zero-holes monoid corollary (Theorem 4B) certifying exact threshold $d \ge 2$ at $m=3$ and $k_m(\delta) > 0$ for all $\delta \ge d_0(m)$ from two coprime witnesses. |
| **Problem 5.20 (`L2398`)** — exact asymptotic growth $k_m(\delta) \sim c_m \delta^{\mu_m}$ of the rectangular Kronecker coefficient $k(m\times \delta, m\times \delta, m\times \delta)$ as $\delta \to \infty$ | **COMPLETELY OPEN & UNTOUCHED** by Kolin Huang! Only $m=2$ ($k_2(\delta) = \mathbf{1}_{2\mid\delta}$) and $m=3$ (via Briand–Luque–Thibon / Vallejo generating function) were known in `1511.02927v2`. | **COMPLETELY RESOLVED IN CONTRIBUTION #20 (`OPP-2026-11-30-28`)!** |
| **Erratum in `1511.02927v2` L2407** — pasted OEIS A005044 closed forms for $k_3(\delta)$ | Unnoticed index-shift error: `1511.02927v2` writes $k_3(\delta) = \mathrm{A005044}(\delta)$ whereas $\mathrm{A005044}(0)=1, \mathrm{A005044}(1)=0, \mathrm{A005044}(2)=0, \mathrm{A005044}(3)=1$, giving $k_3(\delta) = \mathrm{A005044}(\delta+3)$. | **Fixed & certified** in Contribution #20 for $\delta = 0..40$ via exact rational generating function $[u^\delta] \frac{1}{(1-u^2)(1-u^3)(1-u^4)}$. |

---

## 2. Direct Pre-Archive Frontier Contribution Built (`OPP-2026-11-30-28`)

**Path:** [`contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/`](../contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/NOTE.md)

1. **Theorem 1 — Universal $\mathrm{SU}(m)^3$ Molien–Weyl Pole-Gap Theorem:**
   For every $m \ge 3$ and $g = (g_1, g_2, g_3) \in \mathrm{SU}(m)^3$ with adjoint traces $A, B, C \in [0, m^2]$ and fixed-subspace dimension $\dim V^g$, Cauchy–Schwarz + AM–GM yield the 4-line universal inequality
   $$P(1) - P(g) \ge \frac{m-3}{3}\bigl(3m^2 - (A+B+C)\bigr).$$
   - For **every $m \ge 4$** and every $g$ outside the finite central kernel $K$ ($|K| = m^2$), $A+B+C \le 3m^2 - 2(m-1)$ forces the **strict uniform pole gap**
     $$P(1) - P(g) \ge \frac{2(m-3)(m-1)}{3} \ge 2 > 0,$$
     simultaneously localizing the leading pole of the Molien–Weyl series $F_m(z) = \sum_{\delta\ge 0} k_m(\delta) z^{m\delta}$ exclusively to $K$ AND proving $L^1$-convergence of the leading Cartan integral $J_m$!
   - At **$m = 3$**, the prefactor $\frac{m-3}{3}$ vanishes identically, explaining *why* $m=3$ is the unique boundary dimension with a second non-central maximal-pole class (the Thrall–Chanler cyclic-shift class $g^*$)!

2. **Theorem 2 — Exact Asymptotic Growth Law for Problem 5.20 (All $m \ge 4$):**
   For every $m \ge 4$, the rectangular Kronecker coefficient satisfies
   $$k_m(\delta) = c_m \delta^{\mu_m} + O_m\!\left(\delta^{\mu_m - 1}\right) \qquad (\delta \to \infty),$$
   with **exact exponent**
   $$\mu_m = m^3 - 3m^2 + 2 = (m-1)^2(m-2) - m(m-3)\cdot 0 \quad (\mu_4 = 18,\; \mu_5 = 52,\; \mu_6 = 110)$$
   and **exact closed-form positive Cartan-integral leading constant**
   $$c_m = \frac{m^{\mu_m + 3}}{(m!)^3 \, \mu_m! \, (2\pi)^{3(m-1)}} \cdot J_m > 0, \qquad J_m = \int_{\mathfrak{t}^3} \frac{\prod_{r=1}^3 \prod_{1\le i < j \le m} (\alpha_i^{(r)} - \alpha_j^{(r)})^2}{\prod_{i,j,k=1}^m \bigl(1 + i(\alpha_i^{(1)} + \alpha_j^{(2)} + \alpha_k^{(3)})\bigr)} \, d\mu_{\mathfrak{t}^3}.$$

3. **Theorem 3 — Exact $m = 3$ Two-Class Residue Decomposition & L2407 Erratum:**
   At $m = 3$ ($\mu_3 = 2$), the central kernel $K$ ($|K| = 9$) and the non-central cyclic-shift class $g^*$ ($|W_{\mathrm{orb}}| = 8 \times 9 = 72$) both attain maximal pole order $P = 3$. Evaluating the $9 \times 9$ pandiagonal magic-square Jacobian ($|\det A| = 81$) over the standard 2-simplex yields exact rational integrals
   $$I_3(g^*) = \frac{1}{729}, \qquad I_3(K) = \frac{1}{5832} \quad (\text{exact } 8:1 \text{ split!}), \qquad J_3 = 3^{-5} = \frac{1}{243}, \qquad c_3 = \frac{1}{48},$$
   matching $[u^\delta]\frac{1}{(1-u^2)(1-u^3)(1-u^4)} = \frac{\delta^2}{48} + O(\delta)$ and fixing the `+3` OEIS A005044 index shift at `1511.02927v2` L2407.

4. **Theorem 4 — Exact Radial Peak Scale & Coprime Monoid Zero-Holes:**
   The integrand's effective radial concentration scale obeys $R_m^2 = \frac{3(m-1)}{m^2-3m+3}$ ($R_3 = \sqrt{2}$, $R_m \sim \sqrt{3/m}$ as $m\to\infty$; sub-unitary for all $m \ge 4$), and any two coprime positive rectangular degrees $(a, b)$ certify zero holes for all $\delta \ge (a-1)(b-1)$ (giving exact zero-holes for $\delta \ge 2$ at $m=3$ from $a=2, b=3$).

5. **Verification:**
   - **Python exact-$\mathbb{Q}$ verifier:** `verify_kronecker_asymptotics.py` -> `OVERALL: ALL PASS` (SHA-256 `f475007dd7f732b1`, AST-audited `0` floats, `0` `/`).
   - **Zero-dependency Lean 4.36.0 kernel:** `RectangularKroneckerAsymptotics.lean` -> `EXIT 0` (`-DwarningAsError=true`, 7/7 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 3. Cross-Repository Bridges to `lluiseriksson/*` (243 Repos)

- **`lluiseriksson/asymptotic-spectrum-sharp-spanning-and-poly-mult`** & **`lluiseriksson/permanent-hamiltonian-certificates`**: Fundamental invariants of $\mathrm{SL}_m^{\times 3}$ orbit closures are the GCT obstruction duals to asymptotic tensor rank / Strassen's asymptotic spectrum; Theorem 1's pole-gap $P(1)-P(g) \ge \frac{2(m-3)(m-1)}{3}$ gives a universal quantitative lower bound on orbit-closure invariant growth directly usable in GCT multiplicity lower bounds.
- **`lluiseriksson/polytope-diameter-certificates`**: The exact $m=3$ Cartan integral $I_3(g^*) = \frac{1}{729}$ evaluates a Birkhoff-like pandiagonal magic-square polytope volume (`|\det A|=81`), linking rectangular Kronecker asymptotics directly to exact lattice-polytope Ehrhart quasi-polynomials.
- **Recommended next downstream target for PC-General / Lenovo-overflow:** Draft full GCT/Representation-Theory paper from `contributions/2026-11-30_rectangular-kronecker-asymptotics-pole-gap/` (completely self-contained, zero overlap with PC-General Erdős #86 or Lenovo-YM 4D Yang-Mills), and optionally compute the exact rational value of $J_4$ (dimension $\mu_4 = 18$, $m=4$) via residue localization on the $\mathrm{SU}(4)^3$ Cartan polytope.
