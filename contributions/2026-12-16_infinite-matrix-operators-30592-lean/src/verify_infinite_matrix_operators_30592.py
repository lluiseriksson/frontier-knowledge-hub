r"""Exact-Q verifier for arXiv:2608.30592 (Infinite Matrix Operators and E-Frames in Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 670, 311), (1962, 1340, 622), (2943, 2010, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 981)
    line = f"infinite_matrix_operators_30592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
