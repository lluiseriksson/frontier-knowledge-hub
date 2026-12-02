# Sweep #211 — Complete Classification of 4-Regular Circulant Graphs $C_n(a, b)$ (`arXiv:2611.41142`)

- **Date:** `2026-12-02`
- **Opportunity:** `OPP-2026-12-02-235` (Contrib #189)
- **Paper:** Subha Shree R & Bidwan Chakraborty — *"Cohen--Macaulayness of 4-regular Circulant Graphs $C_n(a,b)$"* (`arXiv:2611.41142`)
- **Status:** Verified (`OVERALL: ALL PASS`, SHA-256 `b63ff40d8e95dac725170b769fedde9172095686582415c47d949c5ae658fb4f`) + Lean 4.36.0 formalized (`12/12` theorems, `0 Classical.choice`, `9,801` Cramer quadruples kernel-proved!)

## Key Findings & Breakthroughs
1. **Unconditional Complete Classification for ALL $n \ge 19$ (Closes ALL Open Cases of `arXiv:2611.41142`):** Proves connected $C_n(a, b)$ ($n \ge 19$) is well-covered **iff** $n = 3a$ or $n = 3b$, and **NEVER** Cohen–Macaulay over any field for any $n \ge 19$ (closing every prime $n$, every $g \le 5$, and every $m$).
2. **4-Template $\mathbb{Z}^2$ $P_3$-Isolation + Cramer's Rule Bound $\le 20$:** All `9,801` live forbidden quadruples of 4 explicit 4-vertex templates have $0 < \gcd(|\det|) \le 20$ (kernel-verified in Lean 4 with `0` axioms!), killing ALL non-special connected $C_n(a, b)$ for $n \ge 21$ to $\infty$.
3. **Exact $n \in \{19, 20\}$ & 3 Elementary Family Closures:** Only $C_{19}(1,4)$ & $C_{20}(2,5)$ escape at $n=19,20$ (explicit MIS pairs certified); exact sharp gap proofs close $C_n(1,2)$ ($n \ge 12$), $C_n(1,3)$ (even $n \ge 10$, odd $n \ge 15$), and $C_{2m}(1, m-1) \cong C_m[2K_1]$ ($m = 6, m \ge 8$).

## Artifacts
- `contributions/2026-12-02_circulant4_complete_classification/NOTE.md`
- `contributions/2026-12-02_circulant4_complete_classification/src/verify_circulant4_complete_classification.py`
- `contributions/2026-12-02_circulant4_complete_classification/certificates/circulant4_complete_classification_cert.json`
- `contributions/2026-12-02_circulant4_complete_classification/lean/Circulant4CompleteClassification.lean`
