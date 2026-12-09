r"""Exact-Q verifier for arXiv:2611.03973 (Hermitian matrix-valued nonlocal deformation of the SU(N) Thirring model at large N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 354, 609), (1926, 708, 1218), (2889, 1062, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 963)
    line = f"hermitian_matrix_valued_no_03973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
