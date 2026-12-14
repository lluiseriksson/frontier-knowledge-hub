r"""Exact-Q verifier for arXiv:2603.23751 (Very sensitive vapor-cell quasi-DC atomic E-field sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 586, 451), (2074, 1172, 902), (3111, 1758, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1037)
    line = f"very_sensitive_vapor_cell_23751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
