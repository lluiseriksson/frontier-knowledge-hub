# Cycle #253 — arXiv:2611.39499: Free Resolutions of Symmetric Algebras of Deviation-Three Ideals, Universal Tail Identity, Concrete Realizations & 3 Rigor Errata

- **Paper:** Neeraj Kumar & Aniruddha Saha, *Free resolutions of symmetric algebras of a class of ideals of deviation three*, `arXiv:2611.39499` (`math.AC`).
- **Verification Artifacts:**
  - Exact zero-float pure-stdlib Python verifier: `src/verify_dev3_sym_resolutions.py` (`OVERALL: ALL PASS`, `286 ms`, SHA-256 `a581401e377a2d9a4c5ab029dee5cf97e6855ee40d50f2c484ffc7461d70af85`)
  - Deterministic certificate: `certificates/dev3_sym_resolutions_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/Dev3SymResolutions.lean` (`20 / 20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `9` axiom-free `[]`)

## Key Findings, Extensions & Caught Errata

### 1. Universal Double-Complex Tail Rank Identity (`T1`–`T3`, `T8`–`T9`)
For any deviation-3 ideal with $n = \mu(I) \ge 5$ minimal generators, the truncated double complex $C_i = \bigoplus_{j=0}^i \bigwedge^{5+i} A^n \otimes_A S(-j-4)$ ($0 \le i \le n - 5$) has exact alternating rank:
$$\sum_{i=0}^{n-5} (-1)^i (i + 1) \binom{n}{5 + i} = \sum_{k=4}^{n-1} (-1)^{k-4} \binom{n-1}{k} = \binom{n - 2}{3}$$
(verified for all $n \in \{5, \dots, 30\}$ and formalized constructively in Lean 4). For Application 3.1 ($n = 6$), this gives $\operatorname{rank}(\coker\sigma_1) = 6 - 2 = 4 = \binom{4}{3}$, $\operatorname{rank}(\operatorname{im} i) = 10 - 4 = 6$, and exact Euler characteristic $0$ for the final resolution of $\operatorname{Sym}(\langle J, h \rangle)$ (lines 987–1021) via $\operatorname{rank}(Z_2) = \binom{5}{2} = 10$.

### 2. First Concrete Polynomial Realizations of Application 3.1 & Strictly-Nested `Class I` (Paper Had Zero Examples!)
- **Application 3.1 Realization:** $A = \mathbb{F}_{31}[x, y, z]$, $J = (x, y)^4$ (height-2 perfect Hilbert–Burch ideal, $\mu = 5$, $\operatorname{dev} = 3$), $h = z$ ($A/J$-regular) $\implies \langle J, h \rangle = ((x, y)^4, z)$ ($\mu = 6, \operatorname{ht} = 3, \operatorname{dev} = 3$). Direct exact $\mathbb{F}_{31}$ Koszul homology across degrees $0 \le d \le 21$ verifies:
  - $H_4 = H_5 = H_6 = 0$ identically;
  - $H_0 = A/\langle J, h \rangle$ has Hilbert vector `[1, 2, 3, 4]` (degrees `0..3`, length `10`), and $H_3(\langle J, h \rangle, A) \cong \omega_{A/\langle J, h \rangle}$ has exact reversed Hilbert vector `[4, 3, 2, 1]` (degrees `15..18`, length `10`, minimal generators `4`);
  - Total homology vector `H_totals = [10, 30, 30, 10, 0, 0, 0]` $= 10 \binom{3}{i}$, Euler characteristic $10 - 30 + 30 - 10 = 0$;
  - Lemma 2.1 exact quotient relation $\dim H_t(\langle J, z \rangle)_d = \dim H_t(J)_d - \dim H_t(J)_{d-1}$ verified across all $0 \le t \le 3$ and $0 \le d \le 14$.
- **Strictly-Nested `Class I` Realization:** $I_0 = (x^4, y^2)$ with $z_1 = x u, z_2 = x^2 v, z_3 = x^3 w$ in $A = \kk[x, y, u, v, w]$ gives a strictly ascending colon chain $(x^3, y^2) \subsetneq (x^2, y^2) \subsetneq (x, y^2)$ with $\mu = 5, \operatorname{ht} = 2, \operatorname{dev} = 3$.

### 3. Three Concrete Rigor Errata Caught & Fixed
1. **Erratum #1 (Lines 775 & 799 — Phantom $K_2^{(k)}, K_3^{(k)}$ Terms Breaking Euler Characteristic!):** Stating $(\operatorname{Cone}(\eta''^{(k)}))_\ell = C_{\ell-3}^{(k)} \oplus (K_{\ell+2}^{(k)} \oplus \mathcal{L}_{\ell-2}^{(k)}) \otimes S(-3) \oplus \mathfrak{C}_{\ell-1}^{(k)} \otimes S(-2) \oplus F_{\ell+2}^{(k)} \otimes S(-1)$ *"for all $\ell \ge 0$"* erroneously injects phantom $K_2^{(k)}$ (rank `15` for $n=6$) at $\ell = 0$ and $K_3^{(k)}$ (rank `20`) at $\ell = 1$ where $(\operatorname{Cone}(\eta))_{\ell-2} = 0$, shifting the Euler characteristic by $+5 \ne 0$ (`T10`); must restrict $K_{\ell+2}^{(k)}$ to $\ell \ge 2$ (and $K_{\ell+3}^{(k)}$ on line 775 to $\ell \ge 1$, matching lines 942 and 975–980!).
2. **Erratum #2 (Line 945 — Koszul Complex vs Minimal Free Resolution):** Claims *"a truncation of the Koszul complex on $\langle J, h \rangle$ yields $0 \to A^4 \to A^4 \oplus A^5 \to 0$"* for $\tilde{Z}_1$; in fact $0 \to A^4 \to A^9 \to 0$ is a truncation of the **free resolution of $A/\langle J, h \rangle$** (line 845), NOT the Koszul complex (whose ranks are `(1, 6, 15, 20, 15, 6, 1)`, `T11`)!
3. **Erratum #3 (Line 209 — Diagram Typo):** Prints `\nu_3` instead of `\nu_4` on $K_4$ and `B` instead of `A`.
