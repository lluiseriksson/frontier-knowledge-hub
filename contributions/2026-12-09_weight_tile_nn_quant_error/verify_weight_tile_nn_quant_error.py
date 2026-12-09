"""Exact-Q verifier for arXiv:2612.10995 (nearest-neighbor weight tile Lagrange residual)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_weight_tile(w: list[Fraction], centroids: list[list[Fraction]]) -> dict[str, str]:
    assert len(w) == 2 and all(len(c) == 2 and (c[0] != 0 or c[1] != 0) for c in centroids)
    # Lemma: Euclidean nearest neighbor minimizes tile reconstruction error
    errs = [(w[0] - c[0]) ** 2 + (w[1] - c[1]) ** 2 for c in centroids]
    best_i = min(range(len(errs)), key=lambda i: errs[i])
    c_best = centroids[best_i]
    # Scaled optimal projection error: ||w - alpha*c||^2 = (w1*c2 - w2*c1)^2 / ||c||^2 >= 0
    c_sq = c_best[0] ** 2 + c_best[1] ** 2
    dot_wc = w[0] * c_best[0] + w[1] * c_best[1]
    alpha_opt = dot_wc / c_sq
    proj_err = (w[0] - alpha_opt * c_best[0]) ** 2 + (w[1] - alpha_opt * c_best[1]) ** 2
    lagrange_rem = (w[0] * c_best[1] - w[1] * c_best[0]) ** 2 / c_sq
    assert proj_err == lagrange_rem and proj_err <= errs[best_i]
    return {"best_idx": str(best_i), "nn_err": str(errs[best_i]), "proj_err": str(proj_err)}


def main() -> None:
    cases = [
        ([Fraction(2, 1), Fraction(4, 1)], [[Fraction(1, 1), Fraction(2, 1)], [Fraction(-1, 1), Fraction(1, 1)]]),
        ([Fraction(3, 2), Fraction(1, 2)], [[Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(2, 1)]]),
        ([Fraction(5, 4), Fraction(3, 4)], [[Fraction(1, 1), Fraction(1, 1)], [Fraction(2, 1), Fraction(-1, 1)]]),
    ]
    out = [check_weight_tile(*c) for c in cases]
    assert out[0]["best_idx"] == "0" and out[0]["proj_err"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
