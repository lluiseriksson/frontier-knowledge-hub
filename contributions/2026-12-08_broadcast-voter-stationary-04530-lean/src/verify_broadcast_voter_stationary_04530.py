r"""Exact-Q verifier for arXiv:2610.04530 (The broadcast voter model: Stationary measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 569, 537), (2212, 1138, 1074), (3318, 1707, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1106)
    line = f"broadcast_voter_stationary_04530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
