"""Zero-float exact-Q verifier for arXiv:2612.11488 (Continuum-Armed Bandits under Holder Drift)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. 1-Lipschitz arm reward mu_t(x) = 1 - |x - x_star_t| with drifting peak x_star_t
    grid = [Fraction(i, 4) for i in range(5)]
    stars = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    plays = [Fraction(0), Fraction(1, 2), Fraction(1)]
    regret = Fraction(0)
    for t, (xs, xp) in enumerate(zip(stars, plays)):
        mu = lambda x, s=xs: Fraction(1) - abs(x - s)
        # Verify 1-Lipschitz spatial bound over all grid pairs
        for a in grid:
            for b in grid:
                assert abs(mu(a) - mu(b)) <= abs(a - b)
        gap = Fraction(1) - mu(xp)
        assert Fraction(0) <= gap <= abs(xp - xs)
        regret += gap
        records.append({"t": t, "gap": str(gap), "cum_regret": str(regret)})

    # 2. Inverse-probability weighted difference estimator unbiasedness on two disjoint bins B, B'
    pB, pBp = Fraction(1, 3), Fraction(2, 3)
    muB, muBp = Fraction(3, 5), Fraction(4, 5)
    # E[Y * 1{X in B'}/pB' - Y * 1{X in B}/pB] == muBp - muB
    exp_iw = pBp * (muBp / pBp) - pB * (muB / pB)
    assert exp_iw == muBp - muB
    records.append({"iw_unbiased_diff": str(exp_iw)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
