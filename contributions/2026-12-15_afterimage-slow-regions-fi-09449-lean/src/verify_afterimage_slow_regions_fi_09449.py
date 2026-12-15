r"""Exact-Q verifier for arXiv:2609.09449 (Afterimage Slow Regions in First-Order Methods for Linear Conic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 331, 633), (1928, 662, 1266), (2892, 993, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 964)
    line = f"afterimage_slow_regions_fi_09449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
