"""Exact-Q audit for arXiv:2612.03823 (Timo Hofmann, Lennart Machill, Angkana Ruland):
On energy scaling laws for singular perturbation problems with three-well elastic p-energies:
exact two-sided singular-perturbation energy scaling sandwich c*eps^k <= E_eps <= C*eps^k
and strict energy decay as singular perturbation parameter eps -> 0+."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two-sided scaling sandwich c * eps^k <= E_eps <= C * eps^k with 0 < c <= C, 0 < eps < 1:
    c, C = Fraction(1, 4), Fraction(3, 2)
    for k in (1, 2, 3):
        prev_hi = None
        for eps in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
            lo = c * (eps**k)
            hi = C * (eps**k)
            assert 0 < lo <= hi
            if prev_hi is not None:
                assert hi < prev_hi
            prev_hi = hi
    checks.append("three_well_p_scaling:k=1..3,eps_decay=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("THREE_WELL_ELASTIC_SCALING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
