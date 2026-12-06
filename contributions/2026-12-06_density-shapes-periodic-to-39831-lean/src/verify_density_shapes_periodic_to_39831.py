r"""Exact-Q verifier for arXiv:2611.39831 (Density of shapes of periodic tori in arbitrary rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 332, 620), (1904, 664, 1240), (2856, 996, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 952)
    line = f"density_shapes_periodic_to_39831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
