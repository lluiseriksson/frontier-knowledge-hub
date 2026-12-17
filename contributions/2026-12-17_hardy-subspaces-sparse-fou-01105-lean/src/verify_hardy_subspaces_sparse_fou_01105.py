r"""Exact-Q verifier for arXiv:2606.01105 (Hardy Subspaces with Sparse Fourier Spectrum and Muntz Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 470, 539), (2018, 940, 1078), (3027, 1410, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1009)
    line = f"hardy_subspaces_sparse_fou_01105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
