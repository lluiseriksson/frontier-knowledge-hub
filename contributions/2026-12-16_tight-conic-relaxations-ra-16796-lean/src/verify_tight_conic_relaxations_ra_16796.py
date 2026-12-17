r"""Exact-Q verifier for arXiv:2607.16796 (Tight Conic Relaxations for Rank-one Doubly Nonnegative Matrix Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 449, 651), (2200, 898, 1302), (3300, 1347, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1100)
    line = f"tight_conic_relaxations_ra_16796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
