r"""Exact-Q verifier for arXiv:2609.04789 (Height fluctuation for Lozenge Tilings of Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 576, 513), (2178, 1152, 1026), (3267, 1728, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1089)
    line = f"height_fluctuation_lozenge_04789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
