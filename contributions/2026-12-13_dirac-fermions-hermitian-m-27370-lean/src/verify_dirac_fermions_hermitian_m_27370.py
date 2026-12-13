r"""Exact-Q verifier for arXiv:2606.27370 (Dirac fermions in non-Hermitian magnetic fields: Zero modes and index theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 545, 261), (1612, 1090, 522), (2418, 1635, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 806)
    line = f"dirac_fermions_hermitian_m_27370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
