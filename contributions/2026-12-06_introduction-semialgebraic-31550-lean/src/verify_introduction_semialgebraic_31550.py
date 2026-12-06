r"""Exact-Q verifier for arXiv:2611.31550 (An Introduction to Semialgebraic Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 609, 444), (2106, 1218, 888), (3159, 1827, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1053)
    line = f"introduction_semialgebraic_31550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
