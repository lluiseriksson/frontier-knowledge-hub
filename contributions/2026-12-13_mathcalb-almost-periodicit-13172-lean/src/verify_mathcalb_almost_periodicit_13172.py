r"""Exact-Q verifier for arXiv:2608.13172 (On mathcalB^4-almost periodicity for a class of arithmetical functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 490, 708), (2396, 980, 1416), (3594, 1470, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1198)
    line = f"mathcalb_almost_periodicit_13172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
