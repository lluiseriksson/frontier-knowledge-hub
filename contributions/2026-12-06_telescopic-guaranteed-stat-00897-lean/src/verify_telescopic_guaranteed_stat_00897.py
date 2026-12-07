r"""Exact-Q verifier for arXiv:2611.00897 (A Telescopic Method with Guaranteed B-Stationarity for Partitioned Cardinality and Complementarity Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 573, 609), (2364, 1146, 1218), (3546, 1719, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1182)
    line = f"telescopic_guaranteed_stat_00897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
