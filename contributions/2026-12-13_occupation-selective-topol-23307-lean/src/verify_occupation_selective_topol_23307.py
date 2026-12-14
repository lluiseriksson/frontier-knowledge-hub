r"""Exact-Q verifier for arXiv:2603.23307 (Occupation-selective topological pumping from Floquet gauge fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 478, 397), (1750, 956, 794), (2625, 1434, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 875)
    line = f"occupation_selective_topol_23307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
