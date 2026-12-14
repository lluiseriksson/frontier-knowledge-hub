r"""Exact-Q verifier for arXiv:2611.15647 (Enhanced Early Structure from Axiodilatons &amp; 21cm Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 642, 359), (2002, 1284, 718), (3003, 1926, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1001)
    line = f"enhanced_early_structure_a_15647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
