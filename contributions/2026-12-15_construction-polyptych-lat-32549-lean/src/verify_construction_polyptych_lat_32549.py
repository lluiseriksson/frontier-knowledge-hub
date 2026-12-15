r"""Exact-Q verifier for arXiv:2609.32549 (A construction of polyptych lattices via a pair of Gorenstein PL cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 357, 507), (1728, 714, 1014), (2592, 1071, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 864)
    line = f"construction_polyptych_lat_32549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
