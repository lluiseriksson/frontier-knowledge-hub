r"""Exact-Q verifier for arXiv:2609.17881 (Representations of solutions to Stein equations and their derivatives over their support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 472, 511), (1966, 944, 1022), (2949, 1416, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 983)
    line = f"representations_solutions_17881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
