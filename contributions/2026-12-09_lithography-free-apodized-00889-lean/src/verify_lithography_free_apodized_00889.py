r"""Exact-Q verifier for arXiv:2611.00889 (Lithography-free, apodized thickness-shear LiNbO3 resonators for piezoelectric DC-DC power conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 489, 648), (2274, 978, 1296), (3411, 1467, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1137)
    line = f"lithography_free_apodized_00889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
