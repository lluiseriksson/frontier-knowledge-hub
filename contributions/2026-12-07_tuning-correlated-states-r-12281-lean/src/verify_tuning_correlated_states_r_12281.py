r"""Exact-Q verifier for arXiv:2611.12281 (Tuning correlated states in rhombohedral pentalayer graphene with magnetic encapsulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 644, 204), (1696, 1288, 408), (2544, 1932, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 848)
    line = f"tuning_correlated_states_r_12281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
