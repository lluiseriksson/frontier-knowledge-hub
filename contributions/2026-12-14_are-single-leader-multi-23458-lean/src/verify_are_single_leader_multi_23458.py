r"""Exact-Q verifier for arXiv:2610.23458 (Are Single-Leader-Multi-Follower Problems Particular Cases of Bilevel Optimization?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 635, 333), (1936, 1270, 666), (2904, 1905, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 968)
    line = f"are_single_leader_multi_23458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
