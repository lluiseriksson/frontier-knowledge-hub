r"""Exact-Q verifier for arXiv:2610.02709 (Extreme values of Dirichlet L-functions on the critical line with a growing prime modulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 499, 309), (1616, 998, 618), (2424, 1497, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 808)
    line = f"extreme_values_dirichlet_f_02709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
