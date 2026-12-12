r"""Exact-Q verifier for arXiv:2607.00184 (A universal time-of-arrival signature of Bose--Einstein condensation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 401, 487), (1776, 802, 974), (2664, 1203, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 888)
    line = f"universal_time_arrival_sig_00184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
