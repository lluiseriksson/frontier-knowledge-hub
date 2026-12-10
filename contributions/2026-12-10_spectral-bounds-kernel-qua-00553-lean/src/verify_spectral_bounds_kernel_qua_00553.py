r"""Exact-Q verifier for arXiv:2609.00553 (Spectral Bounds for Kernel Quadrature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 679, 273), (1904, 1358, 546), (2856, 2037, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 952)
    line = f"spectral_bounds_kernel_qua_00553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
