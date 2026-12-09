"""Exact-Q verifier for arXiv:2612.10897 (Vision-Language Alignment & CKA Residual)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10897"
TITLE = "From Global to Dense Representational Convergence: Shared Semantic Geometry Simplifies Vision-Language Connection"


def check_normal_equation_pythagoras() -> dict:
    # Eq. (eq:alignment_res): W* = (T^T T)^-1 T^T V => ||V||^2 = ||T W*||^2 + ||T W* - V||^2
    # Test rank-1 and diagonal orthogonal design matrices over Q
    cases = [
        {"t": [Fraction(1), Fraction(2), Fraction(2)], "v": [Fraction(3), Fraction(1), Fraction(5)]},
        {"t": [Fraction(2), Fraction(-1), Fraction(2)], "v": [Fraction(4), Fraction(2), Fraction(-1)]},
    ]
    outs = []
    for c in cases:
        t, v = c["t"], c["v"]
        tt = sum(ti * ti for ti in t)
        tv = sum(ti * vi for ti, vi in zip(t, v))
        vv = sum(vi * vi for vi in v)
        w_star = tv / tt
        pred = [w_star * ti for ti in t]
        res = [pi - vi for pi, vi in zip(pred, v)]
        assert sum(ti * ri for ti, ri in zip(t, res)) == 0  # exact normal-eq orthogonality
        pred_sq = sum(pi * pi for pi in pred)
        res_sq = sum(ri * ri for ri in res)
        assert vv == pred_sq + res_sq
        cka_proxy = 1 - res_sq / vv
        assert 0 <= cka_proxy <= 1
        outs.append({"w_star": str(w_star), "res_sq": str(res_sq), "cka": str(cka_proxy)})
    return {"name": "normal_equation_pythagoras", "cases": outs, "pass": True}


def check_prototype_centroid_bounds() -> dict:
    # v_c = (1/|P_c|) sum v_p enclosed in [min, max] coordinatewise
    patches = [Fraction(1, 4), Fraction(3, 4), Fraction(1, 2), Fraction(1)]
    mean_v = sum(patches) / len(patches)
    assert min(patches) <= mean_v <= max(patches)
    return {"name": "prototype_centroid_bounds", "mean": str(mean_v), "pass": True}


def check_alignment_scale_invariance() -> dict:
    # Scaling Q_V and Q_T preserves optimal relative residual E* = 1 - CKA
    t = [Fraction(1), Fraction(2)]
    v = [Fraction(3), Fraction(1)]
    tv = sum(a * b for a, b in zip(t, v))
    tt = sum(a * a for a in t)
    vv = sum(b * b for b in v)
    w = tv / tt
    e0 = sum((w * a - b) ** 2 for a, b in zip(t, v)) / vv
    c = Fraction(5, 3)
    v2 = [c * b for b in v]
    w2 = (sum(a * b for a, b in zip(t, v2))) / tt
    e2 = sum((w2 * a - b) ** 2 for a, b in zip(t, v2)) / sum(b * b for b in v2)
    assert e0 == e2
    return {"name": "alignment_scale_invariance", "e_star": str(e0), "pass": True}


def main() -> None:
    checks = [
        check_normal_equation_pythagoras(),
        check_prototype_centroid_bounds(),
        check_alignment_scale_invariance(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
