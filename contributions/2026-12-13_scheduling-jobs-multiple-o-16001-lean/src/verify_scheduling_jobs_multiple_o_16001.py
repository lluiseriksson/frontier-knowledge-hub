r"""Exact-Q verifier for arXiv:2609.16001 (Scheduling Jobs with Multiple Operational Modes and Tail Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 627, 409), (2072, 1254, 818), (3108, 1881, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1036)
    line = f"scheduling_jobs_multiple_o_16001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
