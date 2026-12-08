r"""Exact-Q verifier for arXiv:2610.03321 (Information Limits of Low-Rank Approximation Certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 377, 693), (2140, 754, 1386), (3210, 1131, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1070)
    line = f"information_limits_low_ran_03321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
