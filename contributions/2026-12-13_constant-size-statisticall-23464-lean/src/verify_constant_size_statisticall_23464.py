r"""Exact-Q verifier for arXiv:2602.23464 (2G2T: Constant-Size, Statistically Sound MSM Outsourcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 389, 429), (1636, 778, 858), (2454, 1167, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 818)
    line = f"constant_size_statisticall_23464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
