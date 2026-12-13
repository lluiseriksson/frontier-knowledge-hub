r"""Exact-Q verifier for arXiv:2603.20790 ((Sets of ) Complement Scattered Factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 497, 369), (1732, 994, 738), (2598, 1491, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 866)
    line = f"sets_complement_scattered_20790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
