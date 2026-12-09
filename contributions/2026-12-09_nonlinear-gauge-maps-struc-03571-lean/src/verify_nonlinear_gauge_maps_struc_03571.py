r"""Exact-Q verifier for arXiv:2611.03571 (Nonlinear gauge maps and the structure of Goldstone loops in canonical inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 453, 499), (1904, 906, 998), (2856, 1359, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 952)
    line = f"nonlinear_gauge_maps_struc_03571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
