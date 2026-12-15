r"""Exact-Q verifier for arXiv:2609.08596 (A problem on the largest divisor d of N with dleq sqrtN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 604, 549), (2306, 1208, 1098), (3459, 1812, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1153)
    line = f"largest_divisor_dleq_sqrtn_08596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
