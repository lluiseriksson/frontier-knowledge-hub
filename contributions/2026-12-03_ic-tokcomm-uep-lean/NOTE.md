# IC-TokComm Wireless Image Token Communication: Constructive Lean 4 Universal Importance-Ordered UEP Rearrangement Advantage over Uniform & Reversed Protection, Universal Adaptive LDPC Bit Savings & Zero-Axiom [] UEP Kernel

- **Original Paper:** Junyong Shin, Jinsung Park, Seung-Woo Ko, Jihong Park, Yo-Seb Jeon, [arXiv:2612.02960](https://arxiv.org/abs/2612.02960)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48308fa0b47335d8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ic_tokcomm_uep.py`](src/verify_ic_tokcomm_uep.py), [`lean/IcTokcommUep.lean`](lean/IcTokcommUep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyong Shin, Jinsung Park, Seung-Woo Ko, Jihong Park, and Yo-Seb Jeon ([arXiv:2612.02960](https://arxiv.org/abs/2612.02960), *IC-TokComm: Coordinating Importance and Context for Wireless Image Token Communication*) coordinate importance-ordered unequal error protection (UEP) with adaptive LDPC code rates.

## Our Verified Contribution

1. **Universal Importance-Ordered UEP Rearrangement Advantage (`w2 < w1, p2 < p1 -> UEP strictly beats both uniform average protection by (w1-w2)*(p1-p2) and reversed allocation`), Universal Adaptive LDPC Coded-Bit Savings (`k2 > 0, r1 < r2 -> k1*r2 + k2*r1 < (k1+k2)*r2`) & Zero-Axiom `[]` UEP Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why importance-matched UEP dominates uniform coding.
2. **Importance-Ordered `(w1=4, w2=1)` UEP (`43/10 > 4 > 37/10`) & Adaptive LDPC Coded-Bit Savings (`325 < 400`) Audit (Python `0/0/0`):** certifies exact rational token-communication gains.
