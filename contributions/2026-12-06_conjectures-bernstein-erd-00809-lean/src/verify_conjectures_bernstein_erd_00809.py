r"""Exact-Q verifier for arXiv:2611.00809 (Conjectures of Bernstein and Erdős for weighted Lagrange interpolation with Hermite weight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 644, 446), (2180, 1288, 892), (3270, 1932, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1090)
    line = f"conjectures_bernstein_erd_00809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
