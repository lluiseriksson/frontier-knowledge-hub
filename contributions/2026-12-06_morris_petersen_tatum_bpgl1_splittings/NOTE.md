# `p`-Complete Spectrum-Level Splittings of `BPGL<1>` Cooperations Across All Primes

- **arXiv:** [2509.19542](https://arxiv.org/abs/2509.19542)
- **Authors:** Jackson Morris, Sarah Petersen, Elizabeth Tatum
- **Domain:** Motivic Homotopy Theory, Algebraic K-Theory & Spectral Sequences
- **Theorem Target (`#1039`):** Theorems `A`/`thm:BPGL1homotopyCooperations`, `prop:LightningFlashBGiso`, and `BPGL\langle 1\rangle`-mASS `n`-line (`2509.19542`)

## Core Results Captured

1. **Spectrum-Level Cooperation Splitting Across All Primes (`p`-Complete):**
   Over base fields `F in {C, R, F_q}` (`char(F_q) != p`), despite the absence of motivic Brown-Gitler spectra for odd primes or over `F_q`, the `p`-complete smash product splits as
   `BPGL<1> \wedge BPGL<1> \simeq \bigvee_{k >= 0} \Sigma^{2k(p-1), k(p-1)} BPGL<1>^{< \nu_p(k!) >} \vee V`,
   where `\nu_p(k!)` is the `p`-adic valuation of `k!`, `BPGL<1>^{<n>}` is the `n`-th Adams cover in a minimal `HF_p`-resolution, and `V` is a wedge of suspensions of `HF_p`.
2. **Motivic Brown-Gitler `E(1)_p^\vee`-Comodule Lightning-Flash Decomposition (Proposition `prop:LightningFlashBGiso`):**
   Even without motivic Brown-Gitler spectra, the homology cooperations decompose algebraically via motivic Brown-Gitler comodules `B_0(k) \cong L_p(\nu_p(k!)) \oplus W_k` (`0 -> \Sigma^{2(p-1), p-1} L_p(m-1) -> L_p(m) -> (E(1)_p // E(0)_p)^\vee -> 0`), matching the Margolis `Q_1`-homology generator `x_{\nu_p(k!)}` against `\bar{\xi}_{i_1} ... \bar{\xi}_{i_n}` from the base-`p` expansion of `k`.
3. **Homotopy Ring of Cooperations & `BPGL<1>`-mASS `n`-Line (Theorem `thm:BPGL1homotopyCooperations`):**
   `\pi_{*,*}^F(BPGL<1> \wedge BPGL<1>) \cong \bigoplus_{k >= 0} ((\pi_{*,*}^F BPGL<0>)\{x_0,...,x_{\nu_p(k!)-1}\} \oplus (\pi_{*,*}^F BPGL<1>)\{x_{\nu_p(k!)}\} \oplus W_k)`, specializing at `p = 2` to effective algebraic `K`-theory `kgl \wedge kgl`, and lifting to the `n`-line indexed by `(k_1,...,k_n)` with Adams cover index `m = \sum \nu_p(k_j!)` and stem/weight shift `(2|I|(p-1), |I|(p-1))`.

## Verification Artifacts

- `verify_morris_petersen_tatum_bpgl1_splittings.py`: Zero-float stdlib Python check verifying Legendre's exact identity `\nu_p(k!) = (k - s_p(k))/(p - 1)` for `p in {2, 3, 5, 7}`, `L_p(m)` exact Euler/bidegree decomposition into `m` copies of `E(0)` plus `1` copy of `E(1)`, base-`p` Margolis bidegree conservation, and `n`-line Adams cover index sums.
- `MorrisPetersenTatumBpgl1Splittings.lean`: Lean 4.36.0 formalization of 20 motivic bidegree `(2k(p-1), k(p-1))`, Legendre quotient, and Adams cover shift identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
