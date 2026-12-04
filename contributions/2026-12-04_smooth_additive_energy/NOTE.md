# arXiv:2612.05935 — Constructive Verification, Errata Audit & Tightened Bounds for Additive Energy of Smooth Numbers

- **Paper:** Adam J. Harper, Lilian Matthiesen & Igor E. Shparlinski, *Bounding the Additive Energy of Smooth Numbers*, [arXiv:2612.05935](https://arxiv.org/abs/2612.05935) (`math.NT`).
- **Scope & Verification:** Pure-stdlib zero-float exact verifier ([verify_smooth_additive_energy.py](src/verify_smooth_additive_energy.py), `OVERALL: ALL PASS`, `77 ms`, SHA-256 `305c8883ec3ea641747ddc3ece00035468a2ff1d145bac92880e906cd8595bb2`) + 20-theorem zero-dependency constructive Lean 4.36.0 formalization ([SmoothAdditiveEnergy.lean](lean/SmoothAdditiveEnergy.lean), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary & Key Findings

1. **Finding F1 — Two Concrete Issues in Section 3.3 (Lines 902, 919 & 992, `T12`, `T16`):**
   - **F1a (Line 992 stray `r` typo):** The final parameter choice reads
     $$\ell = \min\left\{\left\lfloor \frac{\zeta \log x (\log\log x)}{4B(\log y)^2} \right\rfloor, \left\lfloor \frac{\log x}{\log y} \right\rfloor r, \left\lfloor \frac{0.49 y}{\log y} \right\rfloor\right\}.$$
     The stray factor `r` (an out-of-scope summation index from lines 931–982) multiplies the second branch by $r \ge 2$, which breaks the required condition $y^\ell \le x$ (line 963) whenever $\lfloor \log x / \log y \rfloor \ge 1$ (`T16`). Removing `r` restores $\ell \le \lfloor \log x / \log y \rfloor \implies y^\ell \le x$.
   - **F1b (Lines 902 & 919 unhandled $n_1 + n_2 = n_3$ singularity):** When summing $W$ over all triples $(n_1, n_2, n_3) \in \mathcal{S}(x, y)^3$ (line 902) and discarding $\nu_p(n_1 + n_2 - n_3) \le k$ (line 919), triples with $n_1 + n_2 = n_3$ (e.g. $194$ such triples already in $\mathcal{S}(60, 5)$) give $n_4 = 0$ with $\nu_p(0) = \infty$, so every $p \le y$ contributes to $V_3$. We prove in `T12` that line 936's divisibility $\nu_p(n_3) = \nu_p(n_1 + n_2)$ still survives because $n_1 + n_2 \ge 2 > 0$, while for $V_1$ the diagonal $n_2 = n_3$ contributes strictly $0$ ($676$ diagonal triples verified in $\mathcal{S}(60, 5)$).

2. **Finding F2 — Hidden Constraint $\varepsilon \le 2\log(3/2)$ on Line 826 (`T9`):**
   - Section 3.2 (line 826) asserts $A \ge \frac{2}{c\varepsilon} \ge \frac{1}{c\log(3/2)}$ for "any (small) $\varepsilon > 0$".
   - Using exact zero-float alternating-series rational bounds $\frac{40546}{100000} < \log(3/2) < \frac{40547}{100000}$ (from partial sums $S_{14}, S_{15}$), we certify (`T9`) that line 826 **fails** for $\varepsilon = \frac{5}{6} \in (0, 1)$ (indeed for all $\varepsilon > 2\log(3/2) \approx 0.81093$), while holding strictly for all $\varepsilon \le \frac{4}{5}$ — in particular for $\varepsilon = \frac{1}{3}$ used on line 833.

3. **Four Exact Constructive Tightenings Across Sections 1–3 (`T1`, `T6`, `T8`, `T14`, `T17`):**
   - **Constant-free Cauchy–Schwarz lower bound (`T1`):** $(2x - 1)\,E(x, y) \ge \Psi(x, y)^4$ (replacing the asymptotic $\gg$ on line 290).
   - **Hockey-stick strengthening of Lemma 2.4 (`T5`–`T6`):** $\Psi_q(q, y) \ge \binom{|P|+k}{k} = \sum_{j=0}^k \binom{|P|+j-1}{j} \ge \binom{|P|+k-1}{k} \ge \frac{|P|^k}{k!} \ge \left(\frac{|P|}{k}\right)^k$.
   - **Sharper binomial threshold in (3.5) (`T8`):** Retaining the linear term $At$ in $(1+t)^A \ge 1 + At + \binom{A}{2}t^2$ lowers the threshold on line 806 from $A \ge \frac{2}{c\varepsilon} + 1$ to $A \ge \frac{2(1-\varepsilon)}{c\varepsilon} + 1$.
   - **Power-mean & harmonic tail sharpenings (`T14`, `T17`):** Universal $(a+b+c)^\ell \le 3^{\ell-1}(a^\ell + b^\ell + c^\ell)$ (saving a factor of $3$ over line 923's $3^\ell$) and universal $\sum_{r=1}^\ell r^\ell < 2\ell^\ell$ for all $\ell \ge 1$ (eliminating any extra factor of $\ell$ in lines 982–985).

4. **Universal Formalization of Core Lemmas & Exact Smooth-Number Computations (`T2`–`T4`, `T7`, `T10`–`T11`, `T13`, `T15`, `T18`–`T20`):**
   - Formalized Lemma 2.3's strict inequality $2k\lfloor \nu/k \rfloor > \nu$ (`T3`, certified exhaustively across all $1,576$ pairs $(n, k)$ on $\mathcal{S}(5000, 11)$) and tight $\alpha \ge 1/2, k \ge 4$ boundary (`T4`); line 730's $\frac{3}{32} > \frac{1}{11}$ (`T7`); line 818 Taylor bound (`T10`); $p$-adic ultrametric coprime lift (`T11`, $9,405$ hits certified on $\mathcal{S}(60, 5)$); and exact smooth energies up to $x = 5000$ (e.g. $x = 100$: $\Psi = 7, 20, 34, 46, 55$ and $E = 91, 1664, 10066, 31198, 61039$ for $y = 2, 3, 5, 7, 11$; $x = 40$ kernel-certified in `T18`–`T19`).

## Artifacts
- Verifier: [verify_smooth_additive_energy.py](src/verify_smooth_additive_energy.py)
- Certificate: [smooth_additive_energy_cert.json](certificates/smooth_additive_energy_cert.json)
- Lean 4.36.0 Proof: [SmoothAdditiveEnergy.lean](lean/SmoothAdditiveEnergy.lean)
