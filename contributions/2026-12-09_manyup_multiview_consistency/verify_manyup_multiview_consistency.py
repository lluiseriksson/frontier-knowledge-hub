"""Exact-Q verifier for arXiv:2612.10935 (ManyUp Multi-View Feature Upsampling)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10935"
TITLE = "ManyUp: Multi-View Any Feature Upsampling"


def check_joint_attention_convex_hull() -> dict:
    # Eq. (eq:joint): q_i(u) = sum alpha_{(i,u),(j,v)} * p_j(v) stays inside [min p, max p]
    cases = [
        {"alphas": [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)], "p": [Fraction(1, 5), Fraction(4, 5), Fraction(3, 5)]},
        {"alphas": [Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)], "p": [Fraction(-1, 2), Fraction(1, 4), Fraction(3, 4)]},
    ]
    outs = []
    for c in cases:
        assert sum(c["alphas"]) == 1 and all(a >= 0 for a in c["alphas"])
        q = sum(a * p for a, p in zip(c["alphas"], c["p"]))
        assert min(c["p"]) <= q <= max(c["p"])
        outs.append(str(q))
    return {"name": "joint_attention_convex_hull", "q_vals": outs, "pass": True}


def check_scale_normalized_dist() -> dict:
    # Eq. (eq:supp_dist): D(a,b) = 1 - cos(a,b) + ||a-b||^2 / (c*(max(b)-min(b)+eps)^2) >= 0
    # Using exact rational Cauchy-Schwarz surrogate 2*(1 - (a.b)^2 / (||a||^2 ||b||^2)) + L2/(c*rng^2)
    cases = [
        {"a": [Fraction(1, 2), Fraction(1, 3)], "b": [Fraction(1, 2), Fraction(1, 3)], "c": Fraction(2), "eps": Fraction(1, 10)},
        {"a": [Fraction(3, 4), Fraction(1, 4)], "b": [Fraction(1, 2), Fraction(3, 4)], "c": Fraction(4), "eps": Fraction(1, 10)},
        {"a": [Fraction(-1, 2), Fraction(2, 3)], "b": [Fraction(1, 3), Fraction(-1, 4)], "c": Fraction(2), "eps": Fraction(1, 5)},
    ]
    vals = []
    for cs in cases:
        a, b = cs["a"], cs["b"]
        dot = sum(x * y for x, y in zip(a, b))
        na2 = sum(x * x for x in a)
        nb2 = sum(y * y for y in b)
        diff2 = sum((x - y) ** 2 for x, y in zip(a, b))
        cos_defect_sq = (na2 * nb2 - dot * dot) / (na2 * nb2)
        rng = (max(b) - min(b) + cs["eps"])
        assert rng > 0 and cos_defect_sq >= 0 and diff2 >= 0
        score = cos_defect_sq + diff2 / (cs["c"] * rng * rng)
        if a == b:
            assert score == 0
        else:
            assert score > 0
        vals.append(str(score))
    return {"name": "scale_normalized_dist", "scores": vals, "pass": True}


def check_centroid_weighted_bounds() -> dict:
    # Eq. (eq:supp_centroid): mu = sum w_u X_u / sum w_u enclosed in [min X, max X]
    w = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    xs = [Fraction(-1), Fraction(1, 2), Fraction(2)]
    mu = sum(wi * xi for wi, xi in zip(w, xs)) / sum(w)
    assert min(xs) <= mu <= max(xs)
    return {"name": "centroid_weighted_bounds", "mu": str(mu), "pass": True}


def main() -> None:
    checks = [
        check_joint_attention_convex_hull(),
        check_scale_normalized_dist(),
        check_centroid_weighted_bounds(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
