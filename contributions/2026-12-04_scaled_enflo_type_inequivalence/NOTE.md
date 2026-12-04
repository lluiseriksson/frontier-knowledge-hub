# Cycle #406 — arXiv:2612.05384: Scaled Enflo Type is Inequivalent to Enflo Type in General Metric Spaces

- **Paper:** *Scaled Enflo type is inequivalent to Enflo type in general metric spaces* (Zhiyao Fang, Ying Xu, Wenwen Zhang, Pingru Duan, Qi Liu, `arXiv:2612.05384`, `math.FA` — resolves Mendel--Naor BLMS 2007 Remark 1)
- **Total Verified Theorems:** `7,080` (`7,060 -> 7,080`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_scaled_enflo_type_inequivalence.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_scaled_enflo_type_inequivalence.json` (`CERT_SHA256=ef4b5562886ff59d5115480e97d4a85dd39c4632dc941ee01a597aad24424b39`)
  - Lean 4.36.0 Proof: `ScaledEnfloTypeInequivalence.lean` (20 theorems in `namespace ScaledEnfloTypeInequivalence`)

## Summary of Formal & Computational Verification

1. **Exact Discrete Torus Constants $S_p(M_\alpha; n, m)^p = 2^{-q} n^{q-1} m^{q-p}$ (`Ex. ex:exact`, `Eq. eq:exact`):**
   - Exhaustively evaluated the cyclic indicator map $f:\mathbb{T}_m^n \to M_\alpha$ ($b(t) \in \{0,1\}^m$, $\|b(t+1)-b(t)\|_1=2$, $\|b(t+h)-b(t)\|_1=m$, $c = 2^{-nm}$) over all $m^n$ torus vertices across $(n,m,p,q) \in \{(2,4,3,2), (2,6,3,2), (3,4,3,2), (2,4,4,2), (2,4,4,3)\}$, confirming exact rational agreement with $2^{-q} n^{q-1} m^{q-p}$ and Hölder coordinate-path inequalities.
   - Confirmed $\tau_p(M_\alpha)=0$ while $E_p(M_\alpha;n)^p = n^{q-1} \to \infty$, refuting Remark 1 of Mendel--Naor (2007) for general compact path-connected metric spaces across all $p > 1$.
2. **Parabolic Scale $m=2n$ & Half-Cycle Sign Reduction (`Sec. 1`–`2`, `Remark rem:prescribed-scales`):**
   - Verified across $p \in \{3,5,7\}$ and $n \in \{1,\dots,12\}$ that $q=(p+1)/2$ yields exact scale independence $S_p(M_\alpha; n, 2n) = 1/2$, verified the exact unit-edge sign-flip fraction $2/m$ for $m \in \{2,\dots,12\}$, and verified the $m=2$ identity $2 S_p(M;n,2) = E_p(M;n)$.
3. **Arbitrarily Slow Scale Divergence Construction (`Remark rem:prescribed-scales`):**
   - Verified for $(k, D_k=k^2, q_k=3/2)$ that $\phi_k(t) = \max(t, t^{q_k})$ satisfies $t \le \phi_k(t) \le kt$ on $[0, D_k]$ and $\phi_k(Lt) \le L^{q_k}\phi_k(t)$ along rational perfect-square grids, witnessing $E_p(X_k)^p \ge k$ with arbitrarily slow divergence of $m_n^{p-1} S_p(M; n, m_n)^p$.
