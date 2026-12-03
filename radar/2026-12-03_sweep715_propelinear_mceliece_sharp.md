# Sweep #715 — `arXiv:2612.03567` (`propelinear_mceliece_sharp`)

- **Date:** 2026-12-03
- **Paper:** Dean Crnković and Andrea Švob, *"McEliece-type cryptosystem based on propelinear codes"* ([arXiv:2612.03567](https://arxiv.org/abs/2612.03567))
- **Opportunity ID:** `OPP-2026-12-03-738`
- **Lemma Ledger ID:** `LEM-2026-12-03-14771`
- **Contribution:** [`contributions/2026-12-03_propelinear_mceliece_sharp/NOTE.md`](../contributions/2026-12-03_propelinear_mceliece_sharp/NOTE.md)
- **SHA-256 Certificate:** `8566a5f171499c6bfa138c1fce4e9b816213ce13c9c3b180246828f0eb4f1eee`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Kernel-Invariance & Public-Key Coset-Linearization Attack:** Proved universally for all abelian propelinear codes that every `x in ker(phi)` is fixed by all `pi in Pi`, so `C'` is a union of `|Pi'|` ordinary binary additive cosets `y_j XOR K'` directly extractable from public key `G'=[G'_vec|G'_perm]`; demonstrated `32/32` (`100%`) plaintext recovery on `C*_16` using ONLY `(G', t)`.
2. **Odd-Prime Kernel Collapse (`K = {0}`) & Fixed-Point Vanishing:** Proved universally for odd exponent `p = 2m+1` that `ker(phi) = {0}` (forcing faithful `C_p^k <= S_n` and rate `<= 1/p`) and every codeword vanishes on all fixed points of `pi_x` (verified with sharp rate-`1/3` exponent-`3` code `C_3`).
3. **Normalizer Keyspace Collapse:** Refuted Sec. 7's `n!` claim for `f`: `|N_{S_n}(Pi_{2^k})| = 6 * 4^{n/4} * (n/4)!` collapses `16!` by `567,567,000x` (`36,864`) and `64!` from `296` bits to `79` bits (`10^{65}x`).
