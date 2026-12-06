# Algebraic `K`-Theory of Green Functors, `K(\underline{F_2})`, and Isotropy `G`-Theory Spectral Sequences

- **arXiv:** [2508.14207](https://arxiv.org/abs/2508.14207)
- **Authors:** David Chan, Noah Wisdom
- **Domain:** Algebraic K-Theory, Equivariant Stable Homotopy & Representation Theory
- **Theorem Target (`#1061`):** Theorems `introthm: F2`, `introthm: K of constant Z`, `introthm: G theory SS`, and `letterthm:splitting` (*The algebraic K-theory of Green functors*)

## Core Results Captured

1. **Exact Computation of `K(\underline{\mathbb{F}_2})` for the Constant `C_2`-Green Functor (Theorem `introthm: F2`):**
   Even though `|C_2| = 2` is NOT invertible in `\underline{\mathbb{F}_2}`, establishes a stable splitting `K(\underline{\mathbb{F}_2}) \simeq K(\mathbb{F}_2) \vee K(\mathbb{F}_2)`, computing all homotopy groups via Quillen's computation: `K_0 = \mathbb{Z}^2`, `K_{2i-1} = (\mathbb{Z}/(2^i - 1))^2`, and `K_{2i} = 0` (`i >= 1`).
2. **`p`-Complete Comparison `K(\underline{\mathbb{Z}})` vs Group Ring `G(\mathbb{Z}[C_{p^n}])` (Theorem `introthm: K of constant Z`):**
   Using Webb's decomposition of `G(\mathbb{Z}[C_{p^n}])` and Arnold/Dugger-Hazel-May finite projective resolution theorems (identifying cohomological Mackey functors with modules over Yoshida's Hecke algebra `\mathcal{H}(G)`), constructs a map `K(\underline{\mathbb{Z}}) -> G(\mathbb{Z}[C_{p^n}])` inducing a `p`-complete equivalence on `2`-connective covers `\tau_{\ge 2} K(\underline{\mathbb{Z}})_p^\wedge \simeq \tau_{\ge 2} G(\mathbb{Z}[C_{p^n}])_p^\wedge`.
3. **Isotropy Spectral Sequence & Greenlees-May Splitting in `G`-Theory (Theorems `introthm: G theory SS`, `letterthm:splitting`):**
   Constructs a strongly convergent isotropy spectral sequence `E^1_{s,t} \cong G_s(R_t) => G_s(R)` collapsing at `E_{n+1}` for any module-Noetherian `C_{p^n}`-Green functor `R`, collapsing at `E_1` into a direct sum `G(R) \simeq \bigoplus_{t=0}^n G(R_t)` (recovering Greenlees's Burnside Mackey splitting `\bigoplus_{i=0}^n G(\mathbb{Z}[C_{p^i}])`) and proving projectives are free over `C_{p^n}`-Green meadows.

## Verification Artifacts

- `verify_chan_wisdom_green_functors_k.py`: Zero-float stdlib Python check verifying (1) `C_{p^n}` subgroup lattice & Greenlees-May/Burnside ghost map rank equality `|\mathrm{Sub}(C_{p^n})| = n + 1` matching `G(\mathrm{Mack}_{C_{p^n}}) = \bigoplus_{i=0}^n G(\mathbb{Z}[C_{p^i}])`, (2) Yoshida Hecke algebra `\mathrm{End}_{\mathbb{Z}[G]}(\bigoplus_{H \le G} \mathbb{Z}[G/H])` rank `= \sum_{H, K} |H \backslash G / K|` for cyclic `p`-groups `C_{p^n}`, and (3) `K_m(\underline{\mathbb{F}_2}) = (\mathbb{Z}/(2^i-1))^2` periodicity vs `2`-adic cyclotomic units `|\mathbb{F}_{2^i}^\times| = 2^i - 1`.
- `ChanWisdomGreenFunctorsK.lean`: Lean 4.36.0 formalization of 20 cyclic `p`-group subgroup lattice `n + 1`, isotropy collapse page `E_{n+1}`, and Burnside Mackey rank identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
