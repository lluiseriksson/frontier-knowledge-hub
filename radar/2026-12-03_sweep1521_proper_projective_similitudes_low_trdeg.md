# Sweep #1521 — Non-$R$-Trivial Proper Projective Similitudes in Low Transcendence Degree (`arXiv:2612.00405`)

- **Date:** 2026-12-03 | **Node:** `msi-knowledge-scout` | **Contrib:** `#1475` | **OPP:** `OPP-2026-12-03-1544` | **LEM:** `LEM-2026-12-03-333315591`
- **Paper:** Karim Johannes Becher & Remi Rasson, *Constructing non-$R$-trivial proper projective similitudes in low transcendence degree* (`arXiv:2612.00405`, `math.RA` / `math.NT` / `math.AG`)
- **Contribution Dir:** `contributions/2026-12-03_proper_projective_similitudes_low_trdeg/`
- **Verification:** Pure-stdlib zero-float exact verifier (`OVERALL: ALL PASS`, `49 ms`, SHA-256 `43399e3d9c78460f066eb2f7da380fa0550b3555f2a11c52d8f4dea0fe7632bd`) + **20/20** zero-dep Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.57 s`).

## Highlights
1. **Strict Strengthening of `Theorem II` / `Theorem 5.1` (`T:Sivatski`) to ALL 7 Quadratic Subextensions (`T1`–`T5`):** Proved the Universal Norm-Composition Identity $(ux+p)^2 - d_1 d_2 (vy)^2 = p(u+x)^2$, supplying explicit closed-form norm witnesses for $p(Z) = Z^4 - 2(a+b)Z^2 + (a-b)^2$ in ALL 7 nontrivial quadratic subextensions $E(\sqrt{d})/E$ ($d \in \{a,b,c,ab,ac,bc,abc\}$), verified across 504 norm witnesses over 72 conic specializations.
2. **Explicit $6\times 6$ Proper Similitude Witness $S \in \mathrm{Sim}^+(\eta_{E'})$ (`T6`–`T10`):** Verified $\disc(\eta) = c(ab t_1 t_2)^2$, constructed an explicit block-diagonal $6\times 6$ matrix $S$ with $S^{\mathsf{t}} D_\eta S = p(Z) D_\eta$ and $\det(S) = p(Z)^3$, and verified the 3D totally isotropic subspace over $K'(\sqrt{a},\sqrt{b},\sqrt{c})$.
3. **Constructive Hilbert 90 (`line 405`), `Lemma 4.5` Witt/Hyperplane, & Mod-4 Parity (`T11`–`T20`):** Replaced non-constructive `[Lam05, VII.3.9]` at `line 405` by the explicit identity $u = (c/\N(u+c))(u+c)^2$ (125 cases), formalized the full principal-divisor mod-4 obstruction & $\ind C \le 2$, and noted the forward-dependency reordering in `Thm. 4.3` (`lines 658–669`) and $r \ge 3$ bound (`T20`).
