# Cycle #404 — arXiv:2612.05741: A Formal Theory of Algebraic Field Extensions

- **Paper:** *A Formal Theory of Algebraic Field Extensions* (David M. Russinoff, `arXiv:2612.05741`, `cs.LO` / ACL2 Workshop 2026, EPTCS 459)
- **Total Verified Theorems:** `7,040` (`7,020 -> 7,040`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_algebraic_field_extensions_acl2.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_algebraic_field_extensions_acl2.json` (`CERT_SHA256=8b9e4ff5500e7f162ff352d70ab0356b859f382eb65e2f0821d8732601cc92e2`)
  - Lean 4.36.0 Proof: `AlgebraicFieldExtensionsAcl2.lean` (20 theorems in `namespace AlgebraicFieldExtensionsAcl2`)

## Summary of Formal & Computational Verification & Audit

1. **Executable Tower Arithmetic & RREF `zero-poly` on $\mathbb{Q}(\sqrt{2})(\sqrt{3})$ (`Sec. defs`–`embeddings`):**
   - Implemented Russinoff's recursive `(p . f)` ACL2 tower representation (`pstrip`, `padd`, `pmul`, `prem`, Bézout `pgcd`, `frecip`, `flift`, `plift`, `ebasis0`, `ecoords0`, `embed`, `embeddingp`, `comp-embedding`) and verified exact `prootp-primitive`, exact Bézout reciprocal multiplication in degree 4 (`fmul(x, frecip(x)) == 1`), basis reconstruction `ebasis0-spans`, and Russinoff's constructive RREF `zero-poly` derivation of minimal polynomial $X^4 - 10X^2 + 1$ for $\alpha = \sqrt{2} + \sqrt{3}$.
   - Verified all 4 Klein $V_4$ Galois automorphisms in `(embeddings F2 F2 Q)` (each coordinate element `car phi` must be lifted into the top ambient target field $k = F_2$, matching `trivial-embedding`!), confirming group closure and involutive composition.
2. **Finite Field $\mathbb{F}_{25}$ Fermat Reciprocal & Non-Galois Cube-Root Bound (`Thm. len-embeddings`):**
   - Exhaustively verified Fermat's-Little-Theorem `brecip(x, 5) = x^3 mod 5`, irreducibility of $t^2 - 2$ over $\mathbb{F}_5$, all 24 nonzero multiplicative inverses inside $\mathbb{F}_{25}$, and Frobenius automorphism $x \mapsto x^5$ matching `embed(x, [-t])`.
   - Verified on $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ that quadratic cofactor $t^2 + st + s^2$ has discriminant $-3s^2 < 0$, yielding strict inequality `1 = len(embeddings) < edegree = 3` in `len-embeddings`.
3. **Minor Drafting Notes (`fields.tex`):**
   - Minor typos noted: line 47 (`"polynoimial"`), line 305 (`"privide"`), line 914 (`"qualificaiton"`).
