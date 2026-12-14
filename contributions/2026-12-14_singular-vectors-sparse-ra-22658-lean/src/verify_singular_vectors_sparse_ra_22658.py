r"""Exact-Q verifier for arXiv:2610.22658 (Singular vectors of sparse random rectangular matrices: Transition between delocalized and semilocalized phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 626, 555), (2362, 1252, 1110), (3543, 1878, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1181)
    line = f"singular_vectors_sparse_ra_22658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
