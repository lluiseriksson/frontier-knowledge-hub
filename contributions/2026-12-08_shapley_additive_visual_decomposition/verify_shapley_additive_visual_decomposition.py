"""Zero-float exact-Q verifier for arXiv:2612.11495 (Shapley Additive Decomposition in 3DQA)."""
from fractions import Fraction
import hashlib
import itertools
import json
import math

def shapley_exact(n, payoffs):
    # v(S) is sum of payoff dict/list over coalition S
    phis = []
    n_fact = math.factorial(n)
    players = list(range(n))
    for j in players:
        others = [p for p in players if p != j]
        phi_j = Fraction(0)
        for k in range(n):
            w = Fraction(math.factorial(k) * math.factorial(n - k - 1), n_fact)
            for S in itertools.combinations(others, k):
                S_set = set(S)
                marginal = payoffs(S_set | {j}) - payoffs(S_set)
                phi_j += w * marginal
        phis.append(phi_j)
    return phis

def main():
    records = []
    # 1. Exact Shapley additive game theorem checks for n = 2, 3, 4
    coeff_sets = [
        [Fraction(3, 4), Fraction(5, 4)],
        [Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)],
        [Fraction(2, 5), Fraction(3, 10), Fraction(-1, 5), Fraction(7, 10)],
    ]
    for coeffs in coeff_sets:
        n = len(coeffs)
        v = lambda S, c=coeffs: sum(c[i] for i in S)
        phis = shapley_exact(n, v)
        assert phis == coeffs
        assert sum(phis) == v(set(range(n)))
        records.append({"n": n, "coeffs": [str(x) for x in coeffs], "efficiency": str(sum(phis))})

    # 2. Combinatorial factorial weight cancellation check sum_{s=0}^{n-1} C(n-1, s) s! (n-1-s)! / n! == 1
    for n in range(1, 8):
        n_fact = math.factorial(n)
        wsum = sum(
            Fraction(math.comb(n - 1, s) * math.factorial(s) * math.factorial(n - 1 - s), n_fact)
            for s in range(n)
        )
        assert wsum == Fraction(1)
        records.append({"n": n, "weight_sum": str(wsum)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
