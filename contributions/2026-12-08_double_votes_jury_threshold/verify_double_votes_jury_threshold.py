"""Zero-float exact-Q verifier for arXiv:2612.11471 (Double Votes & Unanimity)."""
from fractions import Fraction
import hashlib
import json
import math

def bayesian_posterior(rho, pG, pI, n, k):
    # Signal G has prob pG if state G, (1-pI) if state I (pG > 1 - pI)
    num = rho * (pG ** k) * ((1 - pG) ** (n - k))
    den = num + (1 - rho) * ((1 - pI) ** k) * (pI ** (n - k))
    return num / den

def main():
    records = []
    # 1. Exact monotonic Bayesian posteriors across k = 0..n and unique threshold k*
    rho, pG, pI, q = Fraction(1, 2), Fraction(3, 4), Fraction(3, 4), Fraction(3, 5)
    for n in (3, 5, 7):
        posts = [bayesian_posterior(rho, pG, pI, n, k) for k in range(n + 1)]
        assert all(posts[k] < posts[k + 1] for k in range(n))
        assert posts[0] < q < posts[n]
        k_star = next(k for k in range(n + 1) if posts[k] >= q)
        assert 1 <= k_star <= n
        records.append({"n": n, "k_star": k_star, "p_at_kstar": str(posts[k_star])})

    # 2. Second-stage binomial continuation R(k2_hat) monotone nonincreasing in k2_hat
    n, nu = 5, Fraction(2, 3)
    cont_probs = []
    for k2 in range(n + 2):
        r = sum(Fraction(math.comb(n, m)) * (nu ** m) * ((1 - nu) ** (n - m)) for m in range(k2, n + 1))
        assert Fraction(0) <= r <= Fraction(1)
        cont_probs.append(r)
    assert all(cont_probs[i] >= cont_probs[i + 1] for i in range(n + 1))
    assert cont_probs[0] == Fraction(1) and cont_probs[n + 1] == Fraction(0)
    records.append({"cont_probs_monotone": True, "R_unanimity": str(cont_probs[n])})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
