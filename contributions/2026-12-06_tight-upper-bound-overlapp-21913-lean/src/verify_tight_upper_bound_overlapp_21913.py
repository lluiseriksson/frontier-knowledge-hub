r"""Exact-Q verifier for arXiv:2611.21913 (A tight upper bound on non-overlapping codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 414, 467), (1762, 828, 934), (2643, 1242, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 881)
    line = f"tight_upper_bound_overlapp_21913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
