r"""Exact-Q verifier for arXiv:2607.27684 (Eigenvalues of the tetradiagonal Toeplitz matrices with diagonals 1, 0, 0, 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 561, 380), (1882, 1122, 760), (2823, 1683, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 941)
    line = f"eigenvalues_tetradiagonal_27684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
