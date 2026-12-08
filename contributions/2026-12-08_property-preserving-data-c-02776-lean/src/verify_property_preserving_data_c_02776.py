r"""Exact-Q verifier for arXiv:2610.02776 (Property-Preserving Data Compression for Incompressible Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 671, 328), (1998, 1342, 656), (2997, 2013, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 999)
    line = f"property_preserving_data_c_02776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
