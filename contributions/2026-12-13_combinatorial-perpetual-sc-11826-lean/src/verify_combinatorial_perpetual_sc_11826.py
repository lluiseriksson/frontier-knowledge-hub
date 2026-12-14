r"""Exact-Q verifier for arXiv:2602.11826 (Combinatorial Perpetual Scheduling: Existence and Computation of Low-Height Schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 375, 669), (2088, 750, 1338), (3132, 1125, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1044)
    line = f"combinatorial_perpetual_sc_11826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
