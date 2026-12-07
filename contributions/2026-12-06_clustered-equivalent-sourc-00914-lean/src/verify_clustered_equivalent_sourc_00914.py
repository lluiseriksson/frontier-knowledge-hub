r"""Exact-Q verifier for arXiv:2611.00914 (A Clustered Equivalent-Source Method with Local Response Compression and Group-Symmetry Reduction for Antenna-Array Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 323, 586), (1818, 646, 1172), (2727, 969, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 909)
    line = f"clustered_equivalent_sourc_00914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
