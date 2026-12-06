# Sweep #11926 — p-Complete Spectrum-Level Splittings of BPGL<1> Cooperations Across All Primes (`arXiv:2509.19542`, Cycle #1039)

- **Date:** 2026-12-06
- **Paper:** *Splittings of truncated motivic Brown--Peterson cooperations algebras*, `arXiv:2509.19542` (`Motivic Homotopy Theory, Algebraic K-Theory & Spectral Sequences`)
- **Contribution:** [#11195 — `contributions/2026-12-06_morris_petersen_tatum_bpgl1_splittings/NOTE.md`](../contributions/2026-12-06_morris_petersen_tatum_bpgl1_splittings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11956` | **Lemma ID:** `LEM-2026-12-06-333316398`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_morris_petersen_tatum_bpgl1_splittings.py`, `-W error`, 672 checks: Legendre nu_p(k!), Margolis Q_1 bidegree conservation & n-line Adams cover multinomial bounds) + Lean 4.36.0 (`MorrisPetersenTatumBpgl1Splittings.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1e226b14272f4c3cb9e6b320c452f6d778c893e50cab71d6ebf40617c45b5f9c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Motivic Brown-Gitler Bypass (Prop. prop:LightningFlashBGiso): proves B_0(k) ~= L_p(nu_p(k!)) oplus W_k via Margolis Q_0/Q_1 homology even when motivic Brown-Gitler spectra fail to exist at odd primes or over F_q.
- Spectrum Splitting & Effective K-Theory (Thm. thm:BPGL1homotopyCooperations): splits BPGL<1> ^ BPGL<1> into nu_p(k!)-th Adams covers, specializing at p = 2 to kgl ^ kgl and resolving the n-line with Adams index m = sum nu_p(k_j!).
