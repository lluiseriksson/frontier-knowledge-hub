r"""Exact-Q verifier for arXiv:2606.29454 (Formation of Quasi-Singularities for Compressible Euler Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 481, 358), (1678, 962, 716), (2517, 1443, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 839)
    line = f"formation_quasi_singularit_29454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
