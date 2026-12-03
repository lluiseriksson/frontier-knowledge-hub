# Behrend Digit Spheres, Frobenius Orbit Bounds & Quantitative Audit of the Alpöge–Claude RH Proof Analysis (`arXiv:2612.00887`)

- **Target paper:** Leonidas Askianakis (Stanford University), *Recombining earlier mathematics in an AI-assisted proof: The Alpöge–Claude Lean proof of the Riemann hypothesis*, `arXiv:2612.00887` (`math.NT`).
- **Date:** 2026-12-03
- **Running total:** **3,220 / 3,220** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Executive Summary & New Mathematical Contributions

Askianakis audits 58 operations in the Alpöge–Claude Lean 4 proof of RH/GRH, highlighting three mathematical cores — the signed Laplace/Mellin moment inequality (`Lemma 1`), the Behrend digit-sphere construction avoiding simultaneous weighted 3-point relations (`Lemma 2`) together with its Alon–Shapira transfer and $\mathbb{Z}/n\mathbb{Z}$ Frobenius orbit bounds, and the common-host quantifier compatibility / Stepanov–theta-chain balance — alongside an appendix of dependency-graph statistics.

We verify every quantitative claim zero-float over $\mathbb{Z}/\mathbb{Q}$ and formalize **20 theorems** in zero-dependency Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`), delivering three original sharpenings and exact audit findings:

1. **NEW Sharpened Lemma 2 (Coprime Carry-Free Base Theorem, `Theorems 1–4`):**
   - Askianakis's `Lemma 2` requires base $B > 2L(d - 1)$ so that every digit coefficient $c_h = j(v_h - u_h) - i(w_h - u_h)$ satisfies $|c_h| < B$.
   - Dividing any forbidden relation $j(t_2 - t_1) = i(t_3 - t_1)$ ($0 < |i|, |j| \le L, i \neq j$) by $g = \gcd(|i|, |j|)$ yields an equivalent **coprime** relation with $\gcd(|i'|, |j'|) = 1$. For every $L \ge 2$, $\gcd(L, L) = L \ge 2$ excludes $|i'| = |j'| = L$, strictly lowering the maximum sum to $|i'| + |j'| \le 2L - 1$ (`Theorem 3`) and sharpening the carry-free base requirement from $B > 2L(d - 1)$ to
     $$B > (2L - 1)(d - 1)$$
     (`Theorem 4`), saving $d - 1$ per coordinate and a factor of $\left(\frac{2L}{2L-1}\right)^s$ in ambient range $B^s$!
   - We also formalize the geometric non-collinearity step (`Theorem 2`) in **arbitrary dimension $s$ over pure $\mathbb{Z}$** (zero reals, zero division): $2\langle u, \Delta\rangle = -\|\Delta\|^2 \implies j(j - i)\|\Delta\|^2 = 0$, impossible for $j \neq 0, i \neq j, \Delta \neq 0$.

2. **NEW Universal 4-Digit Collision Family Proving Exact Sharpness at $L = 1$ and $L = 2$ (`Theorems 5–6`):**
   - For **every $L \ge 1$ and every $d \ge 2$**, at base $B = (L + 1)(d - 1)$, the three explicit 4-digit vectors on the same sphere $\|u\|^2 = \|v\|^2 = \|w\|^2 = (d - 1)^2 + 1$:
     $$u = (0, 1, d - 1, 0), \qquad v = (d - 1, 0, 0, 1), \qquad w = (d - 1, 1, 0, 0)$$
     satisfy the exact weighted 3-point collision $(i, j) = (-L, 1)$:
     $$1 \cdot (\Phi(v) - \Phi(u)) = (-L) \cdot (\Phi(w) - \Phi(u))$$
     identically!
   - Consequences:
     - At $L = 1$: $B = 2(d - 1)$ ALWAYS collides for every $d \ge 2$, proving Askianakis's $B > 2(d - 1)$ is **100% sharp**.
     - At $L = 2$: $B = 3(d - 1) = (2L - 1)(d - 1)$ ALWAYS collides for every $d \ge 2$, while $B = 3(d - 1) + 1 \le 4(d - 1)$ is strictly collision-free — proving our **sharpened threshold $B > (2L - 1)(d - 1)$ is 100% sharp** (`380` collision witnesses + `135` spheres exhaustively verified)!

3. **Full Formalization of Both $\mathbb{Z}/n\mathbb{Z}$ Frobenius Orbit Bounds, Lemma 1, Common Host & Exact Sec. 7.1 Audit Catch (`Theorems 9–20`):**
   - Formalized both Frobenius orbit bounds in $\mathbb{Z}/n\mathbb{Z}$ (`Theorems 9–11`, audited across `4,686` high-order and `1,355` low-order orbits), Alon–Shapira translation invariance & exact rational constant margin $(3\cdot 131)^2 = 154{,}449 > 73{,}728 = 2\cdot 192^2$ (`Theorems 12–13`), discrete `Lemma 1` (`Theorem 14`), residue survival & Kaczorowski–Pintz window nesting (`Theorem 15`), common-host universal specialization & minimal 2-element `Bool` counterexample (`Theorems 16–17`), theta-chain AM–GM balance (`Theorem 18`), Appendix A 4-node DAG walk scores (`h = [66.666, 11.111, 11.111, 0]`) + exact rational PageRank + elbow $g_{16} = \frac{8785}{19274} \approx 0.4558$ (`Theorem 19`).
   - **Exact Sec. 7.1 Arithmetic Catch (`Theorem 20`):** In Sec. 7.1, the paper reports `8,197,645` cone pairs, `2,345` explicit tags (`2,292` pilot/forwarding), and `8,195,353` pairs "without that level of review." Exact integer arithmetic confirms $8{,}197{,}645 - 2{,}292 = 8{,}195{,}353$, meaning the remainder excludes only the `2,292` pilot/forwarding pairs and retains the `53 = 2,345 - 2,292` non-pilot explicit tags.

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_behrend_sphere_orbit_bounds_rh_audit.py` | **ALL PASS** (`PY_EXIT=0`) | `15 ms`, `135` spheres, `380` universal collisions, `4,686` high-ord + `1,355` low-ord orbits, `g16 = 8785/19274`, SHA-256 `31cc6fd358218b626a00e30735c0f5ceea8dae9827600c93358dfeee84fba7ca` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/BehrendSphereOrbitBoundsRHAudit.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `2.93 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]` |

## Files

- Verifier: `src/verify_behrend_sphere_orbit_bounds_rh_audit.py`
- Certificate: `certificates/behrend_sphere_orbit_bounds_rh_audit_cert.json`
- Lean 4.36.0 Proof: `lean/BehrendSphereOrbitBoundsRHAudit.lean`
