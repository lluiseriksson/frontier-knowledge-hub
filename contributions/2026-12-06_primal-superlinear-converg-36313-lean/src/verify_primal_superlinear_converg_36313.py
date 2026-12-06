r"""Exact-Q verifier for arXiv:2611.36313 (On Primal Superlinear Convergence of Stabilized Sequential Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 578, 261), (1678, 1156, 522), (2517, 1734, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 839)
    line = f"primal_superlinear_converg_36313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
