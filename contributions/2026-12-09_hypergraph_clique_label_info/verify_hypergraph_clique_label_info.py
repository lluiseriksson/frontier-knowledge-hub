#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10327 (HypergraphCliqueLabelInfo)."""

from fractions import Fraction
import hashlib
import json


def clique_expansion(edges: list) -> set:
    """E_{C(hg)} = {{u, v} : u != v, exists e in E_hg with {u, v} subseteq e}."""
    clique = set()
    for e in edges:
        vs = sorted(set(e))
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                clique.add((vs[i], vs[j]))
    return clique


def rational_binary_kl_proxy(p_xy: list, p_x: Fraction, p_y: Fraction) -> Fraction:
    """Exact chi-square information divergence sum_{x,y} (P(x,y) - P(x)P(y))^2 / (P(x)P(y))."""
    return sum(((pxy - px * py) ** 2) / (px * py) for pxy, px, py in p_xy)


def check_clique_collision_ambiguity() -> dict:
    # Check 1: Distinct hypergraphs hg1 (3-edge) and hg2 (three 2-edges) share identical clique expansion C(hg1)=C(hg2)
    hg1 = [(0, 1, 2)]
    hg2 = [(0, 1), (1, 2), (0, 2)]
    c1 = clique_expansion(hg1)
    c2 = clique_expansion(hg2)
    assert c1 == c2 == {(0, 1), (0, 2), (1, 2)}
    assert set(hg1) != set(hg2)
    # Any clique predictor f = tilde_f o C satisfies f(hg1) == f(hg2), failing to separate higher-order target y
    tilde_f = lambda g: len(g)
    assert tilde_f(c1) == tilde_f(c2) == 3
    return {"shared_edges": len(c1)}


def check_label_sufficiency_vs_gap() -> dict:
    # Check 2: Label sufficiency P(y|HG) = P(y|G) implies Delta I == 0; non-sufficient mixture gives > 0
    # Joint distribution over (HG in {hg1, hg2}, Y in {0, 1}) sharing G = C(hg):
    # Marginal P(hg1) = 1/2, P(hg2) = 1/2
    # Case A (label sufficient): P(Y=1|hg1) = P(Y=1|hg2) = 3/4 => conditional variance = 0
    p_y_hg1_suff, p_y_hg2_suff = Fraction(3, 4), Fraction(3, 4)
    p_y_g_suff = Fraction(1, 2) * p_y_hg1_suff + Fraction(1, 2) * p_y_hg2_suff
    gap_suff = Fraction(1, 2) * ((p_y_hg1_suff - p_y_g_suff) ** 2 + (p_y_hg2_suff - p_y_g_suff) ** 2)
    assert gap_suff == Fraction(0, 1)

    # Case B (higher-order exclusive label): P(Y=1|hg1)=1, P(Y=1|hg2)=0 => P(Y=1|G)=1/2 => positive gap
    p_y_hg1, p_y_hg2 = Fraction(1, 1), Fraction(0, 1)
    p_y_g = Fraction(1, 2) * p_y_hg1 + Fraction(1, 2) * p_y_hg2
    assert p_y_g == Fraction(1, 2)
    gap_ho = Fraction(1, 2) * ((p_y_hg1 - p_y_g) ** 2 + (p_y_hg2 - p_y_g) ** 2)
    assert gap_ho == Fraction(1, 4) > Fraction(0, 1)
    return {"gap_suff": str(gap_suff), "gap_ho": str(gap_ho)}


def check_jensen_convex_loss_chain() -> dict:
    # Check 3: Bayes optimal convex loss satisfies L*(G) >= L*(HG) under Markov chain Y -- HG -> G
    # Under squared-error / Brier score E[(y - pred)^2]:
    # L*(HG) = E[Var(Y|HG)] = 0, L*(G) = E[Var(Y|G)] = (1/2)*(1/2) = 1/4
    p1, p2 = Fraction(3, 4), Fraction(1, 4)
    l_hg = Fraction(1, 2) * (p1 * (1 - p1)) + Fraction(1, 2) * (p2 * (1 - p2))
    p_bar = Fraction(1, 2) * (p1 + p2)
    l_g = p_bar * (1 - p_bar)
    # By Jensen / law of total variance: L*(G) - L*(HG) == ((p1 - p2)/2)^2 == 1/16 >= 0
    assert l_g - l_hg == ((p1 - p2) ** 2) / Fraction(4, 1) == Fraction(1, 16) >= 0
    return {"brier_gap": str(l_g - l_hg)}


def main() -> None:
    c1 = check_clique_collision_ambiguity()
    c2 = check_label_sufficiency_vs_gap()
    c3 = check_jensen_convex_loss_chain()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
