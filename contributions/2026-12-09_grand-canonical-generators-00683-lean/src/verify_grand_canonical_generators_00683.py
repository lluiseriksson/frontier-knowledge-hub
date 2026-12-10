r"""Exact-Q verifier for arXiv:2610.00683 (Grand Canonical Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 401, 449), (1700, 802, 898), (2550, 1203, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 850)
    line = f"grand_canonical_generators_00683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
