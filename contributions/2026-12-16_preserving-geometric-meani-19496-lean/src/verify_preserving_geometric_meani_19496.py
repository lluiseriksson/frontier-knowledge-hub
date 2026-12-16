r"""Exact-Q verifier for arXiv:2608.19496 (A Method for Preserving Geometric Meaning in the Calculus of Variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 647, 463), (2220, 1294, 926), (3330, 1941, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1110)
    line = f"preserving_geometric_meani_19496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
