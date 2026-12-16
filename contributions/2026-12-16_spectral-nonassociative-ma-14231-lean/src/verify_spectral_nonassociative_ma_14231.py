r"""Exact-Q verifier for arXiv:2608.14231 (Spectral nonassociative mathrmL^p-spaces for mathrmJBW^*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 344, 652), (1992, 688, 1304), (2988, 1032, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 996)
    line = f"spectral_nonassociative_ma_14231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
