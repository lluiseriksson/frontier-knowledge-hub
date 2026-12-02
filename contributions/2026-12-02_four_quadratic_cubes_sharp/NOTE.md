# Cycle #143 — Four Quadratic Forms Whose Cubes Sum to Zero (`arXiv:2612.00899`): Master 1-Line Identity Across All Mod-6 Classes, Lemma 3 Counterexample & Exact Repair, and Absolute $M_2(\mathbb{Z})$ Orbit Invariant

- **Source paper:** Tathagata Basak, *"Four quadratic forms whose cubes sum to zero"*, `arXiv:2612.00899` (`math.NT`).
- **Contribution directory:** `contributions/2026-12-02_four_quadratic_cubes_sharp/`
- **Verifier (`python -W error`, zero floats):** `src/verify_four_quadratic_cubes_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `7e958e09ef9cf6393525202e5048f60d6600cff5c287e30419c018a68701aab4`, certificate in `certificates/four_quadratic_cubes_sharp_cert.json`).
- **Lean 4.36.0 formalization (`-DwarningAsError=true`):** `lean/FourQuadraticCubesSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `7.78s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free + `1` `[propext]`-only).

---

## Key Discoveries, Repairs & Extensions Beyond `arXiv:2612.00899`

### 1. Master 1-Line Polynomial Identity & Tripling of Theorem 1 to ALL 6 Residue Classes Mod 6
With $A = 2\alpha = (u(z_1+z_3),\; 2uz_2,\; u(z_1-z_3))$, $B = 2\beta = (z_2 + u^3 z_3,\; 2z_1,\; z_2 - u^3 z_3)$, and $\Delta_u(z) := 3(z_1^2 - z_2^2) - (u^6 - 1)z_3^2$, we prove **universally over $\mathbb{Z}$** (Lean Theorems 1–5):
$$f_5(B) - f_5(A) = 0 \quad\text{(identically!)}, \qquad f_4(B) - f_4(A) = -(f_6(B) - f_6(A)) = 2u^3 z_3\,\Delta_u(z),$$
and consequently the **1-line master identity**:
$$q_B(x,y)^3 + q_{-A}(x,y)^3 + q_{-B}(y,x)^3 + q_A(y,x)^3 = -2 u^3 z_3\,\Delta_u(z)\,(x^2 - y^2)^3.$$
This replaces the indirect $Q_u^*(a) \to$ Lemma 3 $\to$ Theorem 1 chain with a single universal identity and **triples Theorem 1's scope** from $u \equiv 2, 4 \pmod 6$ to **all 6 residue classes mod 6**:
- **$u \equiv 1, 5 \pmod 6$ (NEW):** $72 \mid (u^6 - 1)$, i.e. $24 \mid v = (u^6-1)/3$; solutions with $z_1 \equiv z_2 \equiv z_3 \equiv 1 \pmod 2$ yield new primitive integral forms:
  - $u = 5$: $z = (73, 11, 1) \implies \alpha = (185, 55, 180),\; \beta = (68, 73, -57)$, $\gcd = 1$, $\mathrm{disc} = (-130175, 20833)$.
  - $u = 7$: $z = (205, 53, 1) \implies \alpha = (721, 371, 714),\; \beta = (198, 205, -145)$, $\gcd = 1$, $\mathrm{disc} = (-1921535, 156865)$.
- **$3 \mid u$, i.e. $u \equiv 0, 3 \pmod 6$ (NEW):** setting $z_3 = 3w$ gives $z_1^2 - z_2^2 = 3(u^6 - 1)w^2$, yielding new primitive integral forms:
  - $u = 3$: $z = (47, 5, 3) \implies \alpha = (75, 15, 66),\; \beta = (43, 47, -38)$, $\gcd = 1$, $\mathrm{disc} = (-19575, 8745)$.
  - $u = 6$: $z = (383, 82, 3) \implies \alpha = (1158, 492, 1140),\; \beta = (365, 383, -283)$, $\gcd = 1$, $\mathrm{disc} = (-5038416, 559869)$.
- **Denominator-free universal parametrization (all $u, m, n \in \mathbb{Z}$):** $z = (3n^2 + (u^6-1)m^2,\; 3n^2 - (u^6-1)m^2,\; 6mn)$ satisfies $\Delta_u(z) = 0$ identically (Lean Theorem 12).

### 2. Explicit Infinite Counterexample Family & Exact Algebraic Repair of Lemma 3 (`l-k`)
- **Counterexample (Lean Theorem 6):** Under Lemma 3's literal hypotheses ($a_1^3 - A_1^3 = a_2^3 - A_2^3$ and $a_i \neq \pm A_i$), the infinite family $\alpha = (2, b, 1),\; \beta = (-1, -b, -2)$ satisfies $2^3 - 1^3 = (-1)^3 - (-2)^3 = 7$ and $q_\beta(x,y)^3 + q_{-\alpha}(x,y)^3 + q_{-\beta}(y,x)^3 + q_\alpha(y,x)^3 = 0$ identically for **every** $b \in \mathbb{Z}$, yet at $b = 0$ has $k = 0$ while Lemma 3 claims $k^2 = \prod (a_i+A_i)^2(a_i-A_i) = 81$. The bug in Lemma 3's proof is an unchecked $0/0$ division by $D = (a_1-A_1)(a_1+A_1)^2 - (a_2-A_2)(a_2+A_2)^2$.
- **Exact Repair (Lean Theorems 7–8):** Whenever $a_1^3 - A_1^3 = a_2^3 - A_2^3$, we prove the exact identity $3D = (a_2 - A_2)^3 - (a_1 - A_1)^3$ and show $D = 0 \iff a_1 - A_1 = a_2 - A_2 \iff (a_2, A_2) \in \{(a_1, A_1), (-A_1, -a_1)\}$. Adding the non-triviality hypothesis $a_1 - A_1 \neq a_2 - A_2$ makes Lemma 3 exact and complete.

### 3. Absolute $M_2(\mathbb{Z})$ Invariant $R(u)$ Separating All Distinct $u \ge 2$ & Remark 8 Audit
- On $\Delta_u(z) = 0$, $3\,\mathrm{disc}(q_\alpha) = -u^2(u^6-4)z_3^2$ and $3\,\mathrm{disc}(q_\beta) = (4u^6-1)z_3^2$ (Lean Theorem 13). Under ANY integral change of variable $g \in M_2(\mathbb{Z})$ with $\det g \neq 0$, $\mathrm{disc}(q^g) = (\det g)^2 \mathrm{disc}(q)$ (Lean Theorem 14), so the ratio
  $$R(u) := -\frac{\mathrm{disc}(q_\beta)}{\mathrm{disc}(q_\alpha)} = \frac{4u^6 - 1}{u^2(u^6 - 4)}$$
  is an **absolute $M_2(\mathbb{Z})$ invariant**. We prove universally (Lean Theorem 15) that $R(u) > R(u+1)$ for all $u \ge 2$: solutions for distinct $u \ge 2$ can NEVER arise from each other under any integral matrix $g \in M_2(\mathbb{Z})$ (strictly stronger than $\mathrm{GL}_2(\mathbb{Z})$ separation!).
- Audited Remark 8 completely: proved universally $(z_3^2 + 2z_3 + 21)/2 \equiv 12 \pmod{16}$ and $(z_3^2 + 16z_3 - 21)/4 \equiv 1 \pmod 2$ for $z_3 = 4k+1$ (Lean Theorem 16), exhaustively certified $5u^2 + v^2 \not\equiv 12 \pmod{16}$ (Lean Theorem 17), and verified $g = \begin{pmatrix} 2 & 1 \\ -1 & -2 \end{pmatrix}$ maps BOTH Ramanujan forms $(6,4,4), (5,5,-3)$ to Example 7 row 3 via $q_{(5,5,-3)}^g = (7,-17,-17) = q_{-(17,17,-7)}^\lambda$ (Lean Theorem 18).
