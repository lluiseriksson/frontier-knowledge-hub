# Reconfiguration of Plane Drawings by Edge Redrawing (`arXiv:2612.11306`)

- **Cycle:** `#1861` | **Contrib:** `#18372` | **Domain:** `cs.CG` (Computational Geometry & Planar Graph Reconfiguration)
- **Paper:** *Reconfiguration of Plane Drawings by Edge Redrawing*, `arXiv:2612.11306`
- **Python Verifier:** [`verify_plane_drawing_edge_reconfiguration.py`](./verify_plane_drawing_edge_reconfiguration.py) (`python -W error`, exact integer/rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/PlaneDrawingEdgeReconfiguration.lean`](./lean/PlaneDrawingEdgeReconfiguration.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Homological Crossing Criterion (`Ito et al.`):** Two plane drawings $\mathcal{R}, \mathcal{B}$ of a matching $M$ on fixed vertex coordinates can be reconfigured via single-edge redrawings if and only if every edge $e \in E(M)$ obeys $[\operatorname{cross}(e, \mathcal{R}, \mathcal{B})] \in \langle e \rangle$.
2. **Uncrossed Lens Sequence Decomposition (`Lem. existence_uncrossed_lens`, `Lem. seq_differ`):** Whenever $\mathcal{R}(e)$ and $\mathcal{B}(e)$ differ, $\Gamma(e)$ contains an uncrossed lens, decomposing any single-edge planar rerouting into a sequence $\mathcal{R}_1, \dots, \mathcal{R}_t$ of valid plane drawings differing across individual minimal lenses.
3. **Locality Invariant Propagation (`Lem. redraw_lens`, `Cor. reconf_preserves_local`):** Planarity and $\mathcal{B}$-locality are inductively preserved across pseudo-difference lens flips and transitive reconfiguration paths $\mathcal{R} \rightsquigarrow \mathcal{R}'$.
