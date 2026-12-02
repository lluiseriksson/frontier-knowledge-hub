# Sweep #430 — Quantum Step Recursion (QSR): Complete Constructive Lean 4 Proof of Lemma lem:josephus (All Strides 2^a, All Lengths N, Exact Wire-Permutation Invariant) (`arXiv:2612.00446`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Kirill Osipov ([arXiv:2612.00446](https://arxiv.org/abs/2612.00446))
- **Contribution:** `contributions/2026-12-02_quantum-step-recursion-complete-josephus-stride-selection-and-perm-lean` (#413)
- **Verification:** Python `0/0/0` (`3b94148e2e32d4e0`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proof (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves `(J xs).length = xs.length` and `(J xs).count y = xs.count y` (exact wire permutation preserving arbitrary quantum entanglement), base stride `a = 1`, the FULL iterated Lemma `lem:josephus` (`(J^a xs)[k] = xs[(k+1)*2^a - 1]` for EVERY `a >= 0`, EVERY even/odd length `N`, and EVERY `k < floor(N/2^a)`), and a ZERO-AXIOM `N = 16, 17` kernel certificate!
  - **Exhaustive Executable Audit:** verifies bijection, exact unitary inverse `J^{-1} o J = id`, and all `390` power-of-two stride prefixes across `N = 0..64`, `a = 1..6`.
