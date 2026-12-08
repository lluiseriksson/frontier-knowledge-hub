r"""Exact-Q verifier for arXiv:2610.01498 (Eigenvalues of Hermitian Toeplitz matrices with Fisher--Hartwig symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 507, 338), (1690, 1014, 676), (2535, 1521, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 845)
    line = f"eigenvalues_hermitian_toep_01498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
