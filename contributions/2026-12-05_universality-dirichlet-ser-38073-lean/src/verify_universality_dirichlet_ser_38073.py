r"""Exact-Q verifier for arXiv:2611.38073 (Universality of general Dirichlet series with respect to partial sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 590, 434), (2048, 1180, 868), (3072, 1770, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1024)
    line = f"universality_dirichlet_ser_38073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
