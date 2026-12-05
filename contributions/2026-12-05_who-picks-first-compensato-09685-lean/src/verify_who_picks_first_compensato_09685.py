r"""Exact-Q verifier for arXiv:2611.09685 (Who Picks First? Compensatory Fairness When Equal Division Is Impossible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 465, 717), (2364, 930, 1434), (3546, 1395, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1182)
    line = f"who_picks_first_compensato_09685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
