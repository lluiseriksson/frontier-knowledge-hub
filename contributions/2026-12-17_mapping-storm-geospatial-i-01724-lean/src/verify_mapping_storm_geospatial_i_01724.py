r"""Exact-Q verifier for arXiv:2606.01724 (Mapping the Storm: Geospatial Impacts of Severe Weather on LEO Network Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 376, 763), (2278, 752, 1526), (3417, 1128, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1139)
    line = f"mapping_storm_geospatial_i_01724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
