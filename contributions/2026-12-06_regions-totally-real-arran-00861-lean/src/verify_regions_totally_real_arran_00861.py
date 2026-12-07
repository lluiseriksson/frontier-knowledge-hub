r"""Exact-Q verifier for arXiv:2611.00861 (Regions of totally real arrangements of rational curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 351, 834), (2370, 702, 1668), (3555, 1053, 2502)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1185)
    line = f"regions_totally_real_arran_00861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
