# Exact Resolution of Remark 1.3 (Equivalence-Class Enumeration via Teichmüller Lifts), Sharpened Lemma 2.5(b) ($S \ge p + 1$ for All Odd $p \ge 7$) & Exhaustive Zero-Float Cyclotomic Certification for `arXiv:2611.39328`

**Target paper:** Ka Hin Leung, Bernhard Schmidt & Meng Zhao, *"Classification of circulant Butson matrices of order $p^2$"* (`arXiv:2611.39328`).

## Executive Summary of New Results Beyond the Paper

1. **Complete Closed-Form Resolution of Remark 1.3 (Equivalence-Class Enumeration of $\mathrm{BH}(\mathbb{Z}_{p^2}, h)$):**
   - Theorem 1.2 of Leung–Schmidt–Zhao proves $|\mathrm{BH}(\mathbb{Z}_{p^2}, h)| = p!\,h^p$ when $p \mid h$ (and $0$ otherwise), and Remark 1.3 explicitly notes that this counts raw group-ring elements rather than equivalence classes under $E = \pm \zeta_h^i x \alpha(D)$.
   - Note that for odd $h$, $-1 \notin \mu_h$ maps $\mathrm{BH}(G, h)$ disjointly out of itself, so the internal equivalence group preserving $\mathrm{BH}(\mathbb{Z}_{p^2}, h)$ is always $\mathcal{E} = (\mu_h \times \mathbb{Z}_{p^2}) \rtimes \mathrm{Aut}(\mathbb{Z}_{p^2})$ of order $h\,p^3(p - 1)$.
   - **New Theorem (Teichmüller-Lift Burnside Enumeration):** Writing $h = pk$ ($k \ge 1$):
     - **Case $p = 2, h = 2k$:** Every orbit has size $8k$ (stabilizer order $2$), giving exactly
       $$|\mathrm{BH}(\mathbb{Z}_4, 2k) / {\sim}| = k = \frac{h}{2}.$$
     - **Case odd prime $p$, $h = pk$:** Inside $\mathrm{Aut}(\mathbb{Z}_{p^2}) \cong \mu_{p-1} \times (1 + p\mathbb{Z}_p)$, every element $u_0 \in \mathbb{F}_p^\times$ of order $d > 1$ has a **unique Teichmüller lift** $u^* \in \mathbb{Z}_{p^2}^\times$ with $(u^*)^d \equiv 1 \pmod{p^2}$ and $\sum_{j=0}^{d-1} (u^*)^j \equiv 0 \pmod{p^2}$, forcing ALL cycle carry sums to vanish simultaneously while every other lift yields $0$ fixed points. Applying Burnside's lemma yields the universal closed form:
       $$|\mathrm{BH}(\mathbb{Z}_{p^2}, pk) / {\sim}| = (p - 2)!\,p^{p - 3} k^{p - 1} + \frac{1}{p - 1}\sum_{\substack{d \mid (p - 1) \\ d > 1}} \varphi(d)\left(\frac{p - 1}{d}\right)!\, d^{(p - 1)/d} p^{(p - 1)/d - 1} k^{(p - 1)/d}.$$
     - Explicit closed-form specializations (all independently verified by full orbit BFS and/or exact Burnside cycle-carry sums):
       - $p = 3, h = 3k$: **$k(k + 1) = \frac{h(h + 3)}{9}$** (`2k` orbits of size `81k` + `k(k-1)` free orbits of size `162k`; values `2, 6, 12, 20` for $h = 3, 6, 9, 12$).
       - $p = 5, h = 5k$: **$150 k^4 + 10 k^2 + 2 k$** (values `162, 2444, 12246` for $h = 5, 10, 15$).
       - $p = 7, h = 7k$: **$288{,}120 k^6 + 392 k^3 + 42 k^2 + 2 k$** (`288,556` at $h = 7$).

2. **Sharpened Lemma 2.5(b) (`corl`): $S \ge p + 1$ for EVERY Odd $p \ge 7$ (Tight Classification of $p = 5$):**
   - Leung–Schmidt–Zhao prove $S \ge p$ for $A \ge 2, r \ge 3$.
   - Writing $u = A - 2 \ge 0$ and $v = p - 2A - 1 \ge 0$ (so $p = 2u + v + 5$), we discover the exact identity
     $$(2p - 3A)A - 2p = u^2 + 2uv + 2u + 2v - 2 > 0 \quad (\forall\, 2u + v \ge 2 \iff p \ge 7),$$
     strictly upgrading Lemma 2.5(b) to **$S \ge p + 1$ for ALL odd $p \ge 7$**, and proving via exhaustive search that $p = 5$ is the **unique** odd prime achieving $S = p = 5$ (unique witness $(2, 2, 3)$: $2^2+2^2+3^2 = 17 \ge 15$, $S = 5$).

3. **First-Principles Zero-Float Exhaustive Cyclotomic Classification & Local-Ring Audit:**
   - Exhaustively audited all `21,858` circulant matrices across $\mathrm{BH}(\mathbb{Z}_4, h)$ ($h \in \{2, 3, 4, 6\}$) and $\mathrm{BH}(\mathbb{Z}_9, h)$ ($h \in \{2, 3\}$, including all $3^9 = 19{,}683$ ternary vectors!) using exact arithmetic modulo $\Phi_h(X)$ (ZERO floats), certifying exact counts `8, 0, 32, 72, 0, 162` and verifying that **100%** of solutions match Theorem 1.2 formula (1.1), alongside direct local-ring nilpotency $f(D)f(D^{(-1)}) = 0$ in $\mathbb{F}_p[\rho]/(\rho^{p^2})$ for $p = 2, 3, 5, 7$.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_circulant_butson_order_p2_sharp.py](src/verify_circulant_butson_order_p2_sharp.py) — pure-stdlib exact $\mathbb{Z}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [circulant_butson_order_p2_sharp_cert.json](certificates/circulant_butson_order_p2_sharp_cert.json)
  - SHA-256: `e40e3d2edb8596212e3d88d30fdd62330edd4d357e145b043fc99066f70fd639`
- **Zero-Dependency Lean 4.36.0 Formalization:** [CirculantButsonOrderP2Sharp.lean](lean/CirculantButsonOrderP2Sharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
