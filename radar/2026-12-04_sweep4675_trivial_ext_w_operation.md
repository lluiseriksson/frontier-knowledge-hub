# Sweep #4675 — Constructive Lean 4 Formalization & Infinite Fibonacci $\operatorname{Tor}_n$ Generalization for $w$-Operations in Trivial Ring Extensions (`arXiv:2611.39290`)

- **Date:** 2026-12-04
- **Paper:** Qing Li, *The $w$-operation and finiteness conditions in trivial ring extensions*, `arXiv:2611.39290` (`math.AC`)
- **Contribution:** [#4572 — `contributions/2026-12-04_trivial_ext_w_operation/NOTE.md`](../contributions/2026-12-04_trivial_ext_w_operation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4698` | **Lemma ID:** `LEM-2026-12-04-333315661`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`451 ms`, SHA-256 `b958e4402151b60774ca0f033e1ba1dabf3ec2fca116630b315465b55b1257a9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Finding F1 — Infinite Fibonacci Free Resolution & All-Degree $\operatorname{Tor}_n$ Formula (Generalizing Remark 4.10, `T15`–`T16`, `T19`–`T20`):**
   - Proves constructively via local syzygy block exactness over $S = \mathbb{Z} \ltimes \mathbb{F}_2 = \mathbb{Z}[e]/(e^2, 2e)$ that the minimal free resolution of $\mathbb{Z}$ over $S$ has Betti numbers $\beta_n = F_{n+1}$ ($1,1,2,3,5,8,13,21,34,\dots$) and exact Tor groups $\operatorname{Tor}_n^S(\mathbb{Z}, \mathbb{Z}) \cong (\mathbb{Z}/2\mathbb{Z})^{F_n}$ for ALL $n \ge 1$ (strictly exceeding $\operatorname{rank}(M^{\otimes n}) = 1$ for every $n \ge 3$), verified explicitly through degree $8$ and matching the paper's $d_1..d_4$.
2. **Universal `CommRing` / `RMod` Formalization of Sections 2–5 (`T1`–`T14`, `T17`–`T18`):**
   - Formalized `TrivExt R M`, Lemma 3.2 ($G^2 \subseteq IS$, $I^2S \subseteq G$), Theorems 3.3–3.4 ($S$-linear lifts $F_h, F_g$ & converse), Theorem 3.6(2), Examples 3.10–3.11, Remark 4.3, Remark 4.14 (ZCKZ 2024 Theorem 2.4 refutation), Theorem 5.1(2) & (4) (conductor $(R:F)\ltimes M$ & split square-zero isomorphism $F\ltimes I \simeq A$), Proposition 4.10(2), Example 4.21, and Section 5 CPI-extensions / cusp semigroup $\langle 2, 3\rangle$.
