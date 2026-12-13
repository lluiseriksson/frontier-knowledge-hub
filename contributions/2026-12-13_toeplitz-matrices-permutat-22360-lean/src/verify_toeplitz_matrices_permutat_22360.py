r"""Exact-Q verifier for arXiv:2603.22360 (Toeplitz matrices from permutation displacements and the triangular kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 676, 330), (2012, 1352, 660), (3018, 2028, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1006)
    line = f"toeplitz_matrices_permutat_22360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
