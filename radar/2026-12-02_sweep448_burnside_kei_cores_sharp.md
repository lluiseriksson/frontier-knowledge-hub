# Sweep #448 — `arXiv:2612.00582` (Burnside Identities in Involutory Quandles and Group Cores)

- **Contrib:** #431 | **OPP:** `OPP-2026-12-02-477` | **LEM:** `LEM-2026-12-02-14737`
- **Authors:** Amir Saki & Usef Faghihi (`math.GR` / `math.CO`)
- **Contribution:** `contributions/2026-12-02_burnside_kei_cores_sharp/`
- **Headline Improvements:**
  - **Exponential-to-Linear Syntactic Radical Dimension Crush (Prop. 1, odd $m=p^a\ge 3$):** quotienting $A_0$ by the syntactic radical $R_f = \{x : f(A_0^1 x A_0^1)=0\}$ crushes $\dim A_0 = (4^{m+3}-4)/3$ down to **exact linear $\dim A_{\min}(m) = 6m+3$** (odd dim **$3m+1$**, $|Q_{\min}| = p^{3m+1}$ vs $p^{\Omega(4^m)}$) for all odd $m\ge 5$, and **$26$** (odd dim **$11$**, $|Q_{\min}|=3^{11}$) at $m=3$ (`52.5x` smaller than `1,364`), with explicit 26-dim $\mathbb{F}_3$-algebra construction certifying associativity, $u^3=0$ on all odd elements, and $g^3 C(W)\ne C(W)g^3$ ($g^9=1$).
  - **Exact Even-Exponent Kei Cardinalities & Minimal Subkeis (Section 4):** proves $|Q(UT_d(\mathbb{F}_2))| = (d-2)2^{d-1}+1$ for all $d\ge 2$ (`129` at $d=6$) with minimal witness subkei $\langle T_1..T_5\rangle$ of size **`80`** (`38%` smaller, $B_4$ checked on all `6,400` pairs), and $|Q(UT_d(\mathbb{F}_p))| = d p^{d-1}$ (`108` at $p=3,d=4$) with minimal witness subkei of size **`81`** ($B_6$ checked on all `6,561` pairs, order-9 displacement).
  - **Abstract Group-Core & Lemma 1 Formalization:** zero-`Classical.choice` proofs of all kei axioms on $\mathrm{Core}(G)$, displacement iteration $T^n(z)=u^n z v^n$, complete Lemma 1 cancellations at $m=3,5$, and kernel-verified matrix witnesses in $UT_6(\mathbb{F}_2)$ & $UT_4(\mathbb{F}_3)$.
  - **Verification:** `verify_burnside_kei_cores_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `c82bcacee40195eb3d6338ad0fe046754e022415fecafff2eb3ea3c78c74e71c`) + `BurnsideKeiCoresSharp.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
