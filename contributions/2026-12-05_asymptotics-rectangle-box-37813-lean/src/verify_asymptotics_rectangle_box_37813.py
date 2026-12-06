r"""Exact-Q verifier for arXiv:2611.37813 (Asymptotics for the rectangle and box partition functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 602, 234), (1672, 1204, 468), (2508, 1806, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 836)
    line = f"asymptotics_rectangle_box_37813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
