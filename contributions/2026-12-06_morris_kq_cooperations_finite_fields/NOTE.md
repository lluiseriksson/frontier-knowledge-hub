# Rings of Cooperations for Very Effective Hermitian `K`-Theory Over Finite Fields

- **arXiv:** [2509.02786](https://arxiv.org/abs/2509.02786)
- **Author:** Jackson Morris
- **Domain:** Motivic Homotopy Theory, Hermitian K-Theory & Spectral Sequences
- **Theorem Target (`#1056`):** Theorems `A` (`thm:easyExtB0k`, `thm:Ext-A1-B0k-F3`), `B` (`thm:kqsmashkqdifsF5`, `thm:kqsmashkqdifsF3`), and `C` (`thm:C`) (*Rings of cooperations for hermitian K-theory over finite fields*)

## Core Results Captured

1. **`\mathcal{A}(1)^\vee`-Brown-Gitler Decomposition of `\pi_{*,*}^{\mathbb{F}_q}(\mathrm{kq} \otimes \mathrm{kq})` (Theorem A):**
   For finite fields `\mathbb{F}_q` (`\mathrm{char}(\mathbb{F}_q) != 2`), the mod-2 motivic Adams spectral sequence for `\mathrm{kq} \otimes \mathrm{kq}` has `E_2 = \bigoplus_{k >= 0} \Sigma^{4k, 2k} \mathrm{Ext}_{\mathcal{A}(1)^\vee}^{s,f,w}(\mathbb{M}_2^{\mathbb{F}_q}, B_0^{\mathbb{F}_q}(k))` via integral Brown-Gitler comodules, computing `\pi_{*,*}^{\mathbb{F}_q}(\mathrm{kq} \otimes \mathrm{kq})` modulo `v_1`-torsion in both the `q \equiv 1 \pmod 4` (`[-1] = 0`) and `q \equiv 3 \pmod 4` (`\rho = [-1] != 0`) arithmetic regimes.
2. **Differential Reduction to Integral Motivic Cohomology `\mathrm{mASS}^{\mathbb{F}_q}(\mathrm{HZ})` (Theorem B):**
   Unlike over `\mathbb{C}` or `\mathbb{R}`, the spectral sequence does NOT collapse at `E_2`; instead, ALL differentials in `\mathrm{mASS}^{\mathbb{F}_q}(\mathrm{kq} \otimes \mathrm{kq})` are determined by the `\mathrm{Ext}_{\mathcal{A}(1)^\vee}(\mathbb{M}_2^{\mathbb{F}_q})`-module structure and the `k = 0` differentials of `\mathrm{kq}`, which themselves lift from Soule's integral motivic cohomology `H^{-1, w}(\mathbb{F}_q; \mathbb{Z})_2^\wedge \cong \mathbb{Z}/(q^{-w}-1)_2` along `\mathrm{kq} \to \mathrm{HZ}` (and likewise recover Friedlander's `\pi_{*,*}^{\mathbb{F}_q}(\mathrm{ksp})`).
3. **`n`-Line of the `\mathrm{kq}`-Resolution (Theorem C):**
   Determines the full `n`-line `E_2` page and differentials for `\mathrm{kq} \otimes \overline{\mathrm{kq}}^{\otimes n}` indexed by `K = (k_1,...,k_n)` with `(4|K|, 2|K|)` bidegree shifts and `B_0^{\mathbb{F}_q}(K) = \bigotimes_{j=1}^n B_0^{\mathbb{F}_q}(k_j)`, enabling `v_1`-periodic family extraction in `\pi_{*,*}^{\mathbb{F}_q}(\mathbb{S})`.

## Verification Artifacts

- `verify_morris_kq_cooperations_finite_fields.py`: Zero-float stdlib Python check verifying (1) exact Soule 2-complete motivic cohomology exponents `v_2(q^m - 1)` via Lifting-The-Exponent (LTE) contrasting `q \equiv 1 \pmod 4` against `q \equiv 3 \pmod 4`, (2) Adams differential coweight decrement `\Delta(s - w) = -1` and Wood cofiber (`\eta`: `(1,1)`, `\beta`: `(2,1)`) bidegree conservation, and (3) `\mathrm{kq}` `n`-line bidegree `(4|K|, 2|K|)` and Brown-Gitler `\nu_2((2k)!)` / `\nu_2(k!)` arithmetic.
- `MorrisKqCooperationsFiniteFields.lean`: Lean 4.36.0 formalization of 20 `(4k, 2k)` bidegree parity, Adams differential stem-filtration shift, and `q mod 4` arithmetic identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
