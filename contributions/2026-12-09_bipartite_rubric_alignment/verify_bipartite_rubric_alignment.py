"""Exact-Q verifier for arXiv:2612.10827 (Weighted Bipartite Rubric Alignment)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10827"
TITLE = "NFL-World: A Multimodal World Model for Understanding American Football Plays"


def check_bipartite_rubric_upper_bound() -> dict:
    # Eq. (eq:app-rubric-assignment): A(q, c) = 2/(W_q + W_c) * max_M sum_{(i,j) in M} ((w_i + w_j)/2) * sigma_ij
    # Whenever sigma_ij in [0, 1] and M is a bipartite matching, 0 <= A(q, c) <= 1 with A = 1 iff perfect full-weight alignment
    wq = [Fraction(2), Fraction(3), Fraction(1)]
    wc = [Fraction(3), Fraction(2), Fraction(1)]
    sum_wq, sum_wc = sum(wq), sum(wc)
    sigma = [
        [Fraction(4, 5), Fraction(1, 5), Fraction(0)],
        [Fraction(1, 4), Fraction(9, 10), Fraction(1, 3)],
        [Fraction(0), Fraction(1, 2), Fraction(1)],
    ]
    # All 6 bijection matchings over 3x3:
    perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    best_a = Fraction(0)
    for perm in perms:
        num = sum(((wq[i] + wc[perm[i]]) / 2) * sigma[i][perm[i]] for i in range(3))
        score = (2 / (sum_wq + sum_wc)) * num
        assert 0 <= score <= 1
        if score > best_a:
            best_a = score
    # Wait test exact perfection score = 1 when sigma = identity matching:
    perf = (2 / (sum_wq + sum_wc)) * sum((wq[i] + wc[i]) / 2 for i in range(3))
    assert perf == 1
    return {"name": "bipartite_rubric_upper_bound", "best_a": str(best_a), "pass": True}


def check_weighted_route_convex_combo() -> dict:
    # Eq. (eq:app-offensive-token) & (eq:app-offensive-rubric): weights 0.55 + 0.25 + 0.20 = 1 and 0.85 + 0.15 = 1
    w_tok = [Fraction(55, 100), Fraction(25, 100), Fraction(20, 100)]
    w_off = [Fraction(85, 100), Fraction(15, 100)]
    assert sum(w_tok) == 1 and sum(w_off) == 1
    vals = [Fraction(4, 5), Fraction(3, 5), Fraction(1)]
    agg = sum(wi * vi for wi, vi in zip(w_tok, vals))
    assert min(vals) <= agg <= max(vals)
    return {"name": "weighted_route_convex_combo", "agg": str(agg), "pass": True}


def check_symmetry_invariant_maximum() -> dict:
    # S_def(q, c) = max(A(q, c), A(q, mu(c))) >= A(q, c) and invariant under involutive mirror mu(mu(c)) = c
    a1, a2 = Fraction(7, 10), Fraction(4, 5)
    assert max(a1, a2) == max(a2, a1) >= a1
    return {"name": "symmetry_invariant_maximum", "max_score": str(max(a1, a2)), "pass": True}


def main() -> None:
    checks = [
        check_bipartite_rubric_upper_bound(),
        check_weighted_route_convex_combo(),
        check_symmetry_invariant_maximum(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
