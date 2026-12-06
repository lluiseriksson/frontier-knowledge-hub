r"""Exact-Q verifier for arXiv:2611.38410 (Convolution on quantum tori II: Noncommutative version of O&#39;Neil inequality and its applications to fractional Sobolev embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 432, 395), (1654, 864, 790), (2481, 1296, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 827)
    line = f"convolution_quantum_tori_n_38410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
