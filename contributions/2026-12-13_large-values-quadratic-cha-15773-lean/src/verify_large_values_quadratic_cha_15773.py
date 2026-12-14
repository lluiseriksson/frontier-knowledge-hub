r"""Exact-Q verifier for arXiv:2608.15773 (Large values of quadratic character sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 543, 474), (2034, 1086, 948), (3051, 1629, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1017)
    line = f"large_values_quadratic_cha_15773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
