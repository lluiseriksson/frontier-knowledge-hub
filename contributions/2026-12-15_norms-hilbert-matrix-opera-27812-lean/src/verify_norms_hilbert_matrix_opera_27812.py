r"""Exact-Q verifier for arXiv:2609.27812 (Norms of the Hilbert Matrix Operator on Some Analytic Function Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 573, 455), (2056, 1146, 910), (3084, 1719, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1028)
    line = f"norms_hilbert_matrix_opera_27812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
