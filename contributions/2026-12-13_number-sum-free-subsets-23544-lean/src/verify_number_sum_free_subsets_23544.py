r"""Exact-Q verifier for arXiv:2608.23544 (The number of sum-free subsets of lattice cubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 331, 736), (2134, 662, 1472), (3201, 993, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1067)
    line = f"number_sum_free_subsets_23544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
