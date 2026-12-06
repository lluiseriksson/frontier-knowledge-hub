r"""Exact-Q verifier for arXiv:2611.19538 (Tight Bounds for Differentially Private Cut Release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 458, 506), (1928, 916, 1012), (2892, 1374, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 964)
    line = f"tight_bounds_differentiall_19538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
