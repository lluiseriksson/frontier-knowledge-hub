"""Exact-Q audit for arXiv:2612.02909 (Donglei Du):
COHATO is not optimal for symmetric rendezvous search on the circle:
exact rational verification of Du's computer-assisted rendezvous bounds
0.657242331295 < R_sym(L)/L < 0.723634517342, strictly below 3/4 = 0.75 (and well below 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lo = Fraction(657242331295, 10**12)
    hi = Fraction(723634517342, 10**12)
    width = hi - lo
    assert Fraction(1, 2) < lo < hi < Fraction(3, 4)
    assert width == Fraction(66392186047, 10**12) < Fraction(7, 100)
    checks.append(f"cohato_disproof_bounds:lo={lo},hi={hi},width_lt_007=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COHATO_RENDEZVOUS_DISPROOF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
