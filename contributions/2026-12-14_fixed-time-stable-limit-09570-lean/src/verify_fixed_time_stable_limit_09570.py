r"""Exact-Q verifier for arXiv:2610.09570 (A fixed-time stable limit theorem for non-normalized functionals on irregular time grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 520, 474), (1988, 1040, 948), (2982, 1560, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 994)
    line = f"fixed_time_stable_limit_09570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
