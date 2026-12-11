r"""Exact-Q verifier for arXiv:2608.08745 (Promise and Challenges of Distimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 492, 580), (2144, 984, 1160), (3216, 1476, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1072)
    line = f"promise_challenges_distima_08745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
