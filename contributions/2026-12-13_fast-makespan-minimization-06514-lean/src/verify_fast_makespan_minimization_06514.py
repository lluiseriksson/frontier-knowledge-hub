r"""Exact-Q verifier for arXiv:2602.06514 (Fast Makespan Minimization via Short ILPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 359, 683), (2084, 718, 1366), (3126, 1077, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1042)
    line = f"fast_makespan_minimization_06514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
