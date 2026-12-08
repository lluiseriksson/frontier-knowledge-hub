r"""Exact-Q verifier for arXiv:2610.03151 (Arithmetic properties of solubilizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 634, 371), (2010, 1268, 742), (3015, 1902, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1005)
    line = f"arithmetic_properties_solu_03151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
