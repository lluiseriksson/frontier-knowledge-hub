# Piotr Nowak, Sanaz Pooya, Sven Raum & Adam Skalski (arXiv:2511.22164) — Delocalised Traces on Right-Angled Hyperbolic Hecke Algebras

- **Source:** [arXiv:2511.22164](https://arxiv.org/abs/2511.22164) (`delocalised-traces-right-angled-hyperbolic-hecke-algebras.tex`)
- **Authors:** Piotr Nowak, Sanaz Pooya, Sven Raum, Adam Skalski
- **Domain:** Noncommutative Geometry, Operator Algebras & Coxeter Groups

## Core Results

1. **Classification of Delocalised Traces (`thmintro:delocalised-trace-identification-simplified`):**
   On a right-angled Iwahori-Hecke algebra $\mathcal{H}(W, S, q)$, every conjugacy class $\mathcal{O} \subseteq W$ yields a unique trace $\varphi_{\mathcal{O}}$ satisfying $\varphi_{\mathcal{O}}(T_w) = \mathbf{1}_{\mathcal{O}}(w)$ for every element $w$ of minimal length in its conjugacy class, and complex sequences on conjugacy classes parametrize all tracial functionals on $\mathcal{H}$.
2. **Smooth Hecke-Schwartz Algebras (`introthm:Schwartz-algebra-existence`):**
   Extending Puschnigg's hyperbolic group framework via Moussong's criterion (a right-angled Coxeter system $(W, S)$ is hyperbolic iff its commutation graph $\Gamma$ has no induced squares $C_4$), every right-angled hyperbolic Hecke $C^*$-algebra $C^*_{\mathrm{red}}(W, S, q)$ contains a dense holomorphically closed Fréchet subalgebra $\mathcal{S}(W, S, q)$ to which every trace $\varphi_{\mathcal{O}}$ continuously extends.
3. **Faithful K-Theory Pairing Formula (`thmintro:pairing`):**
   Cliques $C \in \mathrm{Cliq}(\Gamma)$ classify finite-order conjugacy classes and freely generate $K_0(C^*_{\mathrm{red}}(W, S, q))$ via projections $p_D$. The exact pairing satisfies:
   $$\varphi_C(p_D) = \begin{cases} 0 & C \not\subseteq D, \\ \prod_{s \in C} \frac{1}{q_s^{1/2} + q_s^{-1/2}} \prod_{s \in D \setminus C} \frac{1}{1 + q_s} & C \subseteq D, \end{cases}$$
   rendering $K_0(C^*_{\mathrm{red}}(W, S, q)) \times \mathbb{R}^{\mathrm{Cliq}(\Gamma)} \to \mathbb{R}$ upper-triangular with strictly positive diagonal and therefore non-degenerate.

## Verification Summary

- `verify_nowak_pooya_raum_skalski_delocalised_hecke_traces.py`: Exact rational (`Fraction`, with $q_s = r_s^2$) verification over Moussong-hyperbolic square-free graphs (`P_5`, `C_5`, `K_{1,4}`, butterfly, chordal diamond `K_4 - e`, `K_4`): checks absence of induced $C_4$ squares, clique enumeration $\mathrm{Cliq}(\Gamma)$, Hecke quadratic projection idempotency $p_s^2 = p_s$, upper-triangularity and exact non-zero determinant of the full $\varphi_C(p_D)$ pairing matrix.
- `NowakPooyaRaumSkalskiDelocalisedHeckeTraces.lean`: 20 Lean 4.36.0 theorems formalizing clique inclusion partial order, empty-clique trace positivity, quadratic Hecke factor bounds, and upper-triangular rank properties (zero bad axioms, zero `omega`).
