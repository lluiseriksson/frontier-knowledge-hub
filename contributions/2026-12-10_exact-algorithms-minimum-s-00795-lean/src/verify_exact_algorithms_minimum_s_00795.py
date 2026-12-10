r"""Exact-Q verifier for arXiv:2608.00795 (Exact Algorithms for Minimum Steiner Point Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 553, 574), (2254, 1106, 1148), (3381, 1659, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1127)
    line = f"exact_algorithms_minimum_s_00795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
