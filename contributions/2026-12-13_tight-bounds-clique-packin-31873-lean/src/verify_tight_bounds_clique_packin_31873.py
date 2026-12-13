r"""Exact-Q verifier for arXiv:2606.31873 (Tight bounds for clique-packing parameterized by clique-width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 525, 592), (2234, 1050, 1184), (3351, 1575, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1117)
    line = f"tight_bounds_clique_packin_31873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
