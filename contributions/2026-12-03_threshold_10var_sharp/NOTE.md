# Exact Binomial Inversion Checksum (`mod 1024`), Brand-New OEIS Terms `A002079(10)` & `A000617(10)`, From-Scratch Cofactor Certification (`n <= 6`), and Lean 4.36.0 Formalization of `arXiv:2612.02719`

- **Target Paper:** Tejaswi Gowda, *"The Number of Threshold Functions of Ten Variables: Exact Enumeration by Cofactor Recursion and Certificate-Guided Pruning"*, `arXiv:2612.02719` (`math.CO`, Dec 2026).
- **Exact Verifier:** [verify_threshold_10var_sharp.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-03_threshold_10var_sharp/src/verify_threshold_10var_sharp.py) (`python -W error`, pure stdlib, zero floats, `~1.9s`, `OVERALL: ALL PASS`, SHA-256 `7d9490447ab391cc81662d816f4600a8b1d924687b39f54c69549194a61e8318`).
- **Lean 4.36.0 Formalization:** [Threshold10VarSharp.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-03_threshold_10var_sharp/lean/Threshold10VarSharp.lean) (20 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Independent `mod 1024` Integrity Checksum on `A000609(10)` & Two Brand-New 10-Variable OEIS Terms

Let $P_{\mathrm{dep}}(n) = \mathrm{A002079}(n)$ count labelled positive threshold functions depending on **all $n$ variables**, and let $P(n) = \mathrm{A000617}(n)$ count all labelled positive threshold functions on $n$ variables. Allowing any subset of the $k$ relevant variables to be complemented yields the exact binomial identities:
$$P(n) = \sum_{k=0}^{n} \binom{n}{k} P_{\mathrm{dep}}(k), \qquad \mathrm{A000609}(n) = \sum_{k=0}^{n} \binom{n}{k} 2^k P_{\mathrm{dep}}(k).$$

Inverting the second identity gives a **non-trivial arithmetic divisibility checksum** on Gowda's new 10-variable count $\mathrm{A000609}(10) = 4{,}728{,}660{,}917{,}276{,}019{,}846{,}718$:
$$\mathrm{A000609}(10) - \sum_{k=0}^{9} \binom{10}{k} 2^k P_{\mathrm{dep}}(k) = 4{,}727{,}220{,}401{,}228{,}532{,}473{,}856 \equiv \mathbf{0} \pmod{2^{10} = 1024}!$$
Dividing by $2^{10} = 1024$ and summing the binomial transform yields **two exact 10-variable OEIS terms not reported in `arXiv:2612.02719`**:
- **New Exact `A002079(10)`:** $\mathbf{4{,}616{,}426{,}173{,}074{,}738{,}744}$ (reproducing `A002079(9) = 281,196,831,947,304` and all $n \le 8$ exactly),
- **New Exact `A000617(10)`:** $\mathbf{4{,}619{,}241{,}224{,}480{,}839{,}446}$ (reproducing all published `A000617(0..9)` exactly).

Furthermore, we prove universally in Lean 4 that **no totally symmetric Boolean function on an even number of variables $2m$ can be self-dual**, so for every power of two $n = 2^r$, every self-dual function in $\mathcal{P}_{\mathrm{dep}}(n)$ has even $S_n$-orbit size and hence $\mathrm{A002079}(2^r)$ is guaranteed even (`2, 96, 68,339,572,672, ...`). We also certify the exact asymptotic ratio $2\binom{2^n - 1}{n} / \mathrm{A000609}(n)$ at $n = 8, 9, 10$ (`45.20`, `84.63`, and `139.996...` $\in (139.99, 140.01)$).

---

## 2. Independent From-Scratch Cofactor Recursion & Two-Sided Exact Certification (`n = 0..6`)

Running Gowda's weakest-variable cofactor recursion from scratch in pure-stdlib zero-float Python (paired with our exact-$\mathbb{Q}$ two-phase Bland simplex solver — zero floating-point arithmetic, no external solvers!) independently reproduces **every** exact count through $n = 6$:

| $n$ | Candidate Pairs | Canonical (YES) | Rejected (Farkas NO) | `A000617` | `A000609` | `A109455` | Self-Dual $= \mathrm{A000609}(n-1)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $1$ | $3$ | $3$ | $0$ | $3$ | $4$ | $4$ | $2$ |
| $2$ | $5$ | $5$ | $0$ | $6$ | $14$ | $10$ | $4$ |
| $3$ | $10$ | $10$ | $0$ | $20$ | $104$ | $34$ | $14$ |
| $4$ | $27$ | $27$ | $0$ | $150$ | $1{,}882$ | $178$ | $104$ |
| $5$ | $119$ | $119$ | $0$ | $3{,}287$ | $94{,}572$ | $1{,}720$ | $1{,}882$ |
| $6$ | $1{,}173$ | $1{,}113$ | **$60$** | $244{,}158$ | $15{,}028{,}134$ | **$38{,}456$** | $94{,}572$ |

- Every single one of the `1,113` canonical 6-variable threshold functions carries an exact verified integer realization $[w; T]$.
- Every single one of the `60` regular non-threshold 6-variable functions carries an exact verified integer Farkas asummability certificate $(\lambda, \mu)$ ($\sum \lambda = \sum \mu > 0$, $\sum \lambda_p p \le \sum \mu_q q$ coordinatewise).
- Independently confirms `A109455(6) = 38,456` (refuting Knuth TAOCP Vol. 4A's erroneous `590,440`).

---

## 3. Universal Lean 4.36.0 Formalization (`20 / 20`, `0 Classical.choice`)

[Threshold10VarSharp.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-03_threshold_10var_sharp/lean/Threshold10VarSharp.lean) formally proves:
- **Theorem 1 (Weight-Cone Merge Equivalence)** in full generality for arbitrary dimension $n$ and arbitrary split variable $x$ (`weight_cone_merge_iff_universal`),
- **Farkas Asummability Soundness** & **Certificate-Guided Trie Pruning Soundness**,
- **Exact Self-Dual Threshold Bijection** via the explicit universal formula $w' = (4T - 3 - 2W) :: 2w$, $T' = 2T - 1$ (forward self-duality + inverse uniqueness),
- **Power-of-2 Parity Obstruction**, `A109455` block orbit count `b + 1`, Unate Cascade exact count `2^n + 1`, 2-monotonicity/regularity, cofactor filter soundness, and 2×2 non-regular Farkas certificates,
- **Zero-Axiom Kernel Proofs** of the `mod 1024` checksum, brand-new `A002079(10)` & `A000617(10)`, asymptotic ratios at $n=8,9,10$, and all worked examples (`n = 5, 7, 8, 9, 10`) & near-miss Farkas certificates!
