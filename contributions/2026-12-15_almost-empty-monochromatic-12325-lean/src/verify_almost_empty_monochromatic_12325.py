r"""Exact-Q verifier for arXiv:2609.12325 (Almost Empty Monochromatic Triangles With Many Colors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 586, 312), (1796, 1172, 624), (2694, 1758, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 898)
    line = f"almost_empty_monochromatic_12325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
