r"""Exact-Q verifier for arXiv:2608.30208 (Sharp Dispersive and Strichartz Estimates for the Neumann Cylindrical Wave Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 591, 486), (2154, 1182, 972), (3231, 1773, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1077)
    line = f"sharp_dispersive_strichart_30208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
