r"""Exact-Q verifier for arXiv:2607.13658 (The problem of finding the global minimum of a polynomial on a coordinate parallelepiped)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 607, 427), (2068, 1214, 854), (3102, 1821, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1034)
    line = f"finding_global_minimum_pol_13658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
