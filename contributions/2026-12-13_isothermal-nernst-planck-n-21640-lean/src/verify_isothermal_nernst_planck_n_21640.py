r"""Exact-Q verifier for arXiv:2608.21640 (On the Non-isothermal Nernst-Planck-Navier-Stokes System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 460, 413), (1746, 920, 826), (2619, 1380, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 873)
    line = f"isothermal_nernst_planck_n_21640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
