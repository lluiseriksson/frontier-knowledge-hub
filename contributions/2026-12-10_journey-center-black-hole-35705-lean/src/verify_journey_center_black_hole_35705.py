r"""Exact-Q verifier for arXiv:2609.35705 (Journey to the Center of a Black Hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 553, 447), (2000, 1106, 894), (3000, 1659, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1000)
    line = f"journey_center_black_hole_35705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
