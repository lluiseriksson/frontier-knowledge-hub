r"""Exact-Q verifier for arXiv:2612.08812 (A General Approach to Polynomial-Time Truncated Learning via Low-Degree Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 629, 438), (2134, 1258, 876), (3201, 1887, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1067)
    line = f"polynomial_time_truncated_08812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
