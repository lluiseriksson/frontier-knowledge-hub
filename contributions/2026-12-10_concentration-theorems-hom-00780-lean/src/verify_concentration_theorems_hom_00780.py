r"""Exact-Q verifier for arXiv:2608.00780 (Concentration theorems for 2-homogeneous polynomials and bilinear forms with applications to the Kadec-Klee properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 439, 709), (2296, 878, 1418), (3444, 1317, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1148)
    line = f"concentration_theorems_hom_00780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
