# Sweep #885 — Zero-Loss Word-Length Escape, Exact Bass–Serre Amalgam Isometry & Constructive Coarse Geometry for Polish Groups (`arXiv:2612.04289`)

- **Date:** 2026-12-03
- **Paper:** Hussain Al-Rasheed, *Singleton Higson Coronas and Coarse Ends of Polish Groups* (`arXiv:2612.04289`, `math.GR`)
- **Contribution:** [`contributions/2026-12-03_polish_coarse_ends_sharp/NOTE.md`](../contributions/2026-12-03_polish_coarse_ends_sharp/NOTE.md)
- **Exact Verifier:** [`verify_polish_coarse_ends_sharp.py`](../contributions/2026-12-03_polish_coarse_ends_sharp/src/verify_polish_coarse_ends_sharp.py) (`OVERALL: ALL PASS`, `538 ms`, zero-float, SHA-256 `67211f2cf5aeb90b...`)
- **Lean 4.36.0 Proof:** [`PolishCoarseEndsSharp.lean`](../contributions/2026-12-03_polish_coarse_ends_sharp/lean/PolishCoarseEndsSharp.lean) (`20/20` theorems, `1.96 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `9` axiom-free `[]`)

## Summary of Sharp Results
1. **Zero-Loss Sharpening of Lemma 4.3:** Eliminated the entire $-1 - 2|x|_K$ additive loss in `Lemma 4.3` via pure integer subadditivity ($m = 2|x|_K + 2$), proving $|g^n|_K \ge |n|$ for all $n \in \mathbb{Z}$.
2. **Exact Bass–Serre Amalgam Isometry & HNN Distortion Collapse (Prop. 5.2):** Proved $|g|_K = \frac{1}{2} d_{T'}(m, gm)$ with zero $+1$ error on $G \setminus C$ for amalgams $A *_C B$ (verified by BFS on $\mathbb{Z}/4\mathbb{Z} *_{\mathbb{Z}/2\mathbb{Z}} \mathbb{Z}/6\mathbb{Z}$), proved sharpness of $2d_T + 1$ for generic HNN extensions, and proved distortion collapse from $2$ to $1$ ($|g|_K \le d_T + 1$) when $C_- = C_+ = A$.
3. **Exact Commensuration Spheres/Balls, Quadratic Slow-Oscillation Radius & 9 Axiom-Free Coarse-Geometry Theorems:** Proved $(d-2)B_d(R) + 2 = d(d-1)^R$ (Example 6.6), $r_n = n(n-1)/2 + 1$ (Corollary 3.5(3)), and axiom-free Lean 4 formalizations of `Prop. 2.4`, `Lemma 2.5`, `Lemma 2.6`, `Lemma 4.1`, `Example 3.8`, `Example 5.1`, and `Example 6.5`.
