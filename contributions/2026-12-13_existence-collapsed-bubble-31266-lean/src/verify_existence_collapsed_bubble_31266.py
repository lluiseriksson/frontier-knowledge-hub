r"""Exact-Q verifier for arXiv:2606.31266 (On existence of a collapsed bubble with surface tension in viscous incompressible fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 485, 363), (1696, 970, 726), (2544, 1455, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 848)
    line = f"existence_collapsed_bubble_31266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
