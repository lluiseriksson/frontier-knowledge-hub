# Cycle #447 (MILESTONE 7,900) — *Proof of Almkvist's conjecture on the unimodality of partition polynomials* (`arXiv:2609.23779`)

- **Authors:** Jianxi Mao, Wenle Shi, Bao-Xuan Zhu
- **Domain:** `math.CO` / `math.NT`
- **OV Check:** `OV=0` (staged `..\papers\2609_23779\MSZ-1008.tex`)

## Core Technical Results Audited & Verified (`Z` & `Q`, zero floats)
1. **Conjecture `con:main` / Theorem `thm:main` (Almkvist's 1985 Conjecture Settled) & Parity Dichotomy:**
   - Verified $F_{r,2}(q)$ is unimodal if and only if $r$ is even across $r \in \{2,\dots,12,21,22\}$, odd-$r$ non-unimodality at $n \in \{2,3,4\}$ ($r=21$) vs even-$r$ unimodality at $n=3,4$ ($r=22$), and the exact Proposition `sc:small` factorization $F_{2k,4}(q) = (1+q)(1+q^3) G(q^2) F_{k,3}(q^2)$ in $\mathbb{Z}[q]$ for $k=1..5$.
2. **Window Induction & Initial Positivity (`fd:window`, `fd:induction`, `fd:initial`, `eq:B=UC`):**
   - Verified the truncated non-negative expansion $(1-q^r)/((1-q^2)(1-q^3)) = \sum_{\ell=0}^{u-1} q^{2\ell}/(1-q^3) + v q^{2u}/(1-q^2)$ up to $q^{2r-1}$ for $r=21..24$ (`B_{r,n}(j) >= 0` for $0 \le j < 2r$), recurrence $c_n(m) - c_n(m-n) = c_{n-1}(m)$, and exact agreement between $B_{r,n}(j)$ and $\sum_\ell u_{n,\ell} c_n(j - r\ell)$ ($n=5,6$).
3. **Exact Quasi-Polynomial Reconstruction & Appendix B Shorter Periods (`lemma-key`, `low:negative-extension`):**
   - Reconstructed all $M_5 = 60$ exact cubic polynomials $P_s(x) \in \mathbb{Q}[x]$ interpolating $c_5(60t + s)$, verifying uniform leading coefficient $\frac{1}{5!\,3!} = \frac{1}{720}$, exact evaluation at $t=4,5$, and complete vanishing of $P_s(m)$ across the negative extension window $-13 \le m \le -1$.
   - Shifted to $R_s(x) = P_s(x - 7)$, confirming Appendix B's shorter periods $p_{5,1} = 2$ and $p_{5,2} = 1$, plus all CRT factorizations of $M_n = \operatorname{lcm}(2,\dots,n)$ for $n=5..11$.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_almkvist_unimodality_proof.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `AlmkvistUnimodalityProof.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
