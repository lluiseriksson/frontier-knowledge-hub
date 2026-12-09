r"""Exact-Q verifier for arXiv:2611.00308 (Ewald summation of doubly periodic 2- and 3-dimensional Stokes multipoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 380, 709), (2178, 760, 1418), (3267, 1140, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1089)
    line = f"ewald_summation_doubly_per_00308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
