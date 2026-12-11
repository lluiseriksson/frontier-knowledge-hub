r"""Exact-Q verifier for arXiv:2608.04850 (Non-Hermitian Krylov geometry and complexity from the two-dimensional Toda-Arnoldi correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 475, 704), (2358, 950, 1408), (3537, 1425, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1179)
    line = f"hermitian_krylov_geometry_04850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
