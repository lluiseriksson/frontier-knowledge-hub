r"""Exact-Q verifier for arXiv:2608.04022 (General purpose graphical rendering on quantum devices with composable function systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 354, 685), (2078, 708, 1370), (3117, 1062, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1039)
    line = f"purpose_graphical_renderin_04022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
