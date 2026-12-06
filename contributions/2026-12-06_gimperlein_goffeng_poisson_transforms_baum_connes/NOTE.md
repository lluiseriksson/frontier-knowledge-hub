# Sharp Mapping Properties of Poisson Transforms and the Baum–Connes Conjecture (Gimperlein–Goffeng, `arXiv:2512.10018`)

- **Cycle:** `964`
- **Date:** `2026-12-06`
- **Paper:** *Sharp mapping properties of Poisson transforms and the Baum-Connes conjecture* (`poissonv12.tex`)
- **Authors:** Heiko Gimperlein, Magnus Goffeng
- **ArXiv:** `2512.10018` (`math.KT`, `math.AP`, `math.OA`)
- **Primary Lemma:** `gimperlein_goffeng_poisson_transforms_baum_connes`
- **Verification:** `OVH Python (verify_gimperlein_goffeng_poisson_transforms_baum_connes.py, -W error) + Lean 4.36.0 (GimperleinGoffengPoissonTransformsBaumConnes.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Sharp Heisenberg-Sobolev Mapping of the Szegő Map (`Theorem conja`):**
   For a connected real rank one semisimple Lie group $G$ (same rank as maximal compact $K$), minimal parabolic $P = MAN$, and irreducible $K$-type $(\mathcal{V}, \tau)$ with Knapp–Wallach character $\nu_{\mathcal{V}} = s_{\mathcal{V}} \alpha$, the Poisson/Szegő transform extends continuously with closed range to
   $$S_{\mathcal{V}} \colon W^{-s_{\mathcal{V}}}_H(P\backslash G, \mathbb{H}_{\nu_{\mathcal{V}}}) \to L^2(K\backslash G, \mathbb{V}),$$
   with Heisenberg zeroth-order source projection $P_{\mathcal{V}}$ mapping $W^{-s_{\mathcal{V}}}_H / \ker(S_{\mathcal{V}})$ $G$-equivariantly isomorphically onto the discrete series representation of lowest $K$-type $\lambda$ ($S_{\mathcal{V}}^\dagger S_{\mathcal{V}}$ is a Knapp–Stein intertwiner of Heisenberg order $-2 s_{\mathcal{V}}$).
2. **Quantitative Helgason Analogue (`Corollary remarkkwszeggeneric`):**
   For weighted $L^2(K\backslash G, \mathbb{V}; \mathsf{a}^t)$ ($t > 0$ large), $P_\nu \colon W^r_H(P\backslash G, \mathbb{H}_\nu) \to L^2(K\backslash G, \mathbb{V}, \mathsf{a}^t)$ is continuous iff $r \ge -\mathrm{Re}(s) - t/2$.
3. **Furstenberg Compactness & Julg's Baum–Connes Conjecture (`Theorem conjb`):**
   For any smooth function $b \in C^\infty(Z)$ on the Furstenberg compactification $Z = K\backslash G \cup P\backslash G$, $[S_{\mathcal{V}}, b]$ extends continuously to $W^{-s_{\mathcal{V}} - 1/2}_H$ and is **compact** as an operator $W^{-s_{\mathcal{V}}}_H \to L^2(K\backslash G, \mathbb{V})$ (`[S_{\mathcal{V}}, b]^\dagger [S_{\mathcal{V}}, b]` has order $-2s_{\mathcal{V}} - 1$), completing the remaining open analytical conjecture of Julg's Baum–Connes program in real rank one.
