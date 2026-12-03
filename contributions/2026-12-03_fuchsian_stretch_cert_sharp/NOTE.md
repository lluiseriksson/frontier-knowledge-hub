# Cycle #183 — Exponential-to-Polynomial Automaton Potential Certification ($714\times$ Reduction vs. $708{,}588$ Groupings), Combinatorial Repairs, and Zero-Float Hyperboloid / Lean 4 Audit of `arXiv:2612.02643`

- **Source paper:** Aaron Benda, Joseph Hummel, Kaius Noble, and Prajith Velicheti, *"Certifying the maximal stretch ratio for a pair of convex cocompact Fuchsian free group representations"*, [arXiv:2612.02643](https://arxiv.org/abs/2612.02643) (`math.GR`).
- **Artifacts in this bundle:**
  - Zero-float outward-rounded (`10^18` integer interval) verifier: [`src/verify_fuchsian_stretch_cert_sharp.py`](src/verify_fuchsian_stretch_cert_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, `2.48s`).
  - Deterministic SHA-256 certificate: [`certificates/fuchsian_stretch_cert_sharp_cert.json`](certificates/fuchsian_stretch_cert_sharp_cert.json) (`24bce613596a7672632f0803adb5291435791a6b180072b6188c9aa9062b8e2e`).
  - Zero-dependency Lean 4.36.0 formalization (20 theorems, `4.09s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/FuchsianStretchCertSharp.lean`](lean/FuchsianStretchCertSharp.lean).

---

## 1. Sharp Mathematical & Algorithmic Advance: Automaton Potential Certification ($714\times$ Reduction, Eliminating Exponential $m$)

To certify that $u = ab$ is the unique maximal-stretch optimizer for the Appendix 7.1 once-punctured torus Schottky pair $(\rho_1, \rho_2)$, `arXiv:2612.02643` sets $n = 6, m = 7$ and brute-forces **all $|G(7, 6)| = 4 \cdot 3^{11} = 708{,}588$ groupings** (scaling exponentially in **both** $m$ and $n$).

We replace grouping enumeration $G(m, n)$ completely by a **polynomial-time Bellman–Ford / Karp Vertex-Potential Certificate** on the exact **forbidden-$v^{n/k+1}$ de Bruijn automaton** $G^*_{u,n}$:
- For $n = 6, u = ab$ ($C(ab) = \{ab, ba, AB, BA\}$), the base reduced-word de Bruijn graph $D_6$ has only **$324$ vertices** ($4 \cdot 3^4$) and **$972$ edges** ($|P(6)| = 4 \cdot 3^5$).
- Splitting only the 4 optimizer states $\{ababa, babab, ABABA, BABAB\}$ by run counter $r \in \{0, 1, 2\}$ (forbidding $r = 2 \to 3$, which is precisely $v^4$ of length $n + k = 8$) yields a **`332`-vertex, `992`-edge** automaton $G^*_{ab,6}$ — **`714\times` fewer objects than `708,588` groupings** — where entering an optimizer run ($r = 0 \to 1$) pays $+\beta^{\epsilon, u}$ directly on that single transition.
- **Universal Telescoping Potential Theorem (`automaton_certifies_all_non_optimizers_universal` in Lean 4):** Any vertex potential $\pi : V(G^*_{u,n}) \to \mathbb{Z}$ satisfying $w(e) + \pi(x) - \pi(y) \le -M < 0$ on all $992$ edges forces every nonempty closed walk $z'$ in $G^*_{u,n}$ to have total weight $\le -|z'| M < 0$ by exact telescoping, hence $\beta(z) < 0$ for **every** $z \in W - \Omega(u)$ simultaneously for **all $m$**.
- Running this certifier in **100% zero-float outward-rounded `10^18` integer interval arithmetic** directly on the Appendix 7.1 $\mathrm{SL}_2(\mathbb{Q})$ matrices certifies `u = ab` with:
  - **Raw closing error ($\beta^{\epsilon, u}_0 \approx 0.97000$):** all $992 / 992$ edges strictly satisfy $W_{\text{upper}}(e) + \pi_0(x) - \pi_0(y) \le -0.15 < 0$ (`MCM ≈ -0.1588`).
  - **$\mu = 1$ tradeoff error (Appendix 7.3, $\beta^{\epsilon, u}_1 \approx 0.44457$):** all $992 / 992$ edges strictly satisfy $W_{\text{upper}}(e) + \pi_1(x) - \pi_1(y) \le -0.23 < 0$ (`MCM ≈ -0.2340`, $+47\%$ larger margin).

---

## 2. Formal Diagnosis & Repair of Three Technical Gaps in `arXiv:2612.02643`

1. **Definition 5.1 (line 875 — Off-by-one & Out-of-bounds Slice, `def_5_1_off_by_one_and_repair_universal`):** A grouping $g \in G(m, n)$ has length $m + n - 1$ (valid indices $0 \dots m + n - 2$). The paper's condition "$g_{[i, i+n+k]}$ for $i \le m - k$" has length $n + k + 1 \ne |v^{n/k+1}|$ and reaches index $m + n > m + n - 2$ (out of bounds by 2). The exact repaired condition is $g_{[i, i+n+k-1]} \ne v^{n/k+1}$ for $0 \le i \le m - k - 1$.
2. **Definition 5.2 & Proof of Theorem 5.4 (lines 880, 945 — $\Xi$ Undercount & Equality Gap, `def_5_2_xi_undercount_and_repair_universal`, `repaired_grouping_averaging_theorem_universal`):** Restricting $\Sigma(f)$ to $i \le m - k$ instead of $0 \le i \le m - 1$ leaves only $m - k + 1 < m$ starting positions whenever $k \ge 2$, undercounting each shortened block by $k - 1$ and breaking $\sum \Xi \ge j m$. With the repaired range $0 \le i \le m - 1$, each shortened block lies in all $m$ cyclic groupings and yields the repaired **inequality** $\sum_{i'=0}^{l'-1} \Xi(z'_{[i', i'+m+n-2]}) \ge j m$ (not equality $= j m$, because $z'$ may also contain unshortened copies of $v^{n/k}$).
3. **Section 2.4 (line 264 — Missing $\log$ in Thurston Metric Display, `appendix_7_1_stretch_advantage_and_section_2_4_check`):** Since $\ell_i(\gamma) = 2 \log \Lambda(\rho_i(\gamma))$, $\ell_2(\gamma)/\ell_1(\gamma) = \log \Lambda(\rho_2(\gamma)) / \log \Lambda(\rho_1(\gamma))$ (not $\Lambda(\rho_2(\gamma))/\Lambda(\rho_1(\gamma))$).

---

## 3. Complete Zero-Float & Pure-Kernel Lean 4 Audit of Appendix 7.1

- Verified exact $\det = 1$, Fricke trace identities, and **all 17/17 table word traces** $(\operatorname{tr}_1(w), \operatorname{tr}_2(w))$ and stretch ratios (`ab: 1.28895` down to `aB: 0.91508`) in both Python zero-float interval arithmetic and pure Lean 4 kernel (`decide`).
- Proved universally that $\mathrm{SL}_2(\mathbb{R})$ acts by exact Lorentz isometries on the hyperboloid $\mathbb{H}^2 \subset \mathbb{R}^{2,1}$ (`hyperboloid_lorentz_invariance_universal`), and kernel-certified that all 4 Dirichlet walls of $F_1$ and $F_2$ are strictly spacelike and pairwise strictly ultraparallel (`appendix_7_1_dirichlet_walls_ultraparallel_certified`).
- Audited all $972 / 972$ preprocessed words of $P(6)$ (`162 / 972 = 16.67%` positive, maximum at `abABab`, exact $\beta^\epsilon(v^3) \in \{0.91095, 0.93002, 0.97000, 0.87097\}$) with **0 discrepancies**.
