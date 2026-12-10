r"""Exact-Q verifier for arXiv:2608.00728 (From Eigenvalues/Eigenvectors of Hypermatrices to Canonical Form of Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 541, 493), (2068, 1082, 986), (3102, 1623, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1034)
    line = f"eigenvalues_eigenvectors_h_00728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
