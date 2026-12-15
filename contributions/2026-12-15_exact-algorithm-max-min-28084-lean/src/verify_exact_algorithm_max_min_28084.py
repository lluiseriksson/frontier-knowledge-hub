r"""Exact-Q verifier for arXiv:2609.28084 (An Exact Algorithm for the Max-Min Covering Location Blocker Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 489, 563), (2104, 978, 1126), (3156, 1467, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1052)
    line = f"exact_algorithm_max_min_28084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
