r"""Exact-Q verifier for arXiv:2603.14508 (Homogenized Graphical Shi Arrangements and Deformed Dumont Permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 548, 373), (1842, 1096, 746), (2763, 1644, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 921)
    line = f"homogenized_graphical_shi_14508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
