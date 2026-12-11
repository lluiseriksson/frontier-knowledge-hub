"""Exact-Q verifier for arXiv:2612.17093 Cost-Aware Distributionally Robust Optimization."""
import hashlib
import json
from fractions import Fraction


def check_sublevel_telescoping_bound():
    # Ordered levels r_1 <= r_2 <= r_3 <= r_4 with indicator membership from nested Xi_1 sub Xi_2 sub Xi_3 sub Xi_4
    r = [Fraction(1, 2), Fraction(1, 1), Fraction(7, 4), Fraction(3, 1)]
    for k in range(1, 5):
        # xi in Xi_k iff indicator_i = 1 for i >= k
        inds = [1 if i >= k else 0 for i in range(1, 4)]
        val = r[3] - sum((r[i] - r[i - 1]) * inds[i - 1] for i in range(1, 4))
        assert val == r[k - 1]
    return {"r_levels": [str(x) for x in r]}


def check_kolmogorov_smirnov_fsd_weights():
    n = 5
    gamma = Fraction(1, 5)
    q = [Fraction(0, 1)]
    for i in range(1, n + 1):
        q.append(max(Fraction(0, 1), Fraction(i, n) - gamma))
    q.append(Fraction(1, 1))
    w = [q[i] - q[i - 1] for i in range(1, n + 2)]
    assert all(wi >= 0 for wi in w)
    assert sum(w) == Fraction(1, 1)
    assert w == [Fraction(0, 1), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5)]
    return {"weights": [str(x) for x in w]}


def check_weighted_worst_case_expectation():
    w = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)]
    sublevel_max = [Fraction(2, 1), Fraction(4, 1), Fraction(8, 1)]
    wc = sum(wi * si for wi, si in zip(w, sublevel_max))
    saa = Fraction(1, 3) * sum(sublevel_max)
    assert wc == Fraction(17, 3)
    assert saa == Fraction(14, 3)
    assert wc >= saa
    return {"wc": str(wc), "saa": str(saa)}


def main():
    r1 = check_sublevel_telescoping_bound()
    r2 = check_kolmogorov_smirnov_fsd_weights()
    r3 = check_weighted_worst_case_expectation()
    payload = {"arxiv": "2612.17093", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
